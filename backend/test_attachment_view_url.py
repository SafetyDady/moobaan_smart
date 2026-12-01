"""Read-only private attachment access; no database or R2 network calls."""
import unittest
import uuid
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from botocore.exceptions import ClientError, EndpointConnectionError
from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.api import attachments
from app.core.deps import get_current_user
from app.db.session import get_db


class AttachmentViewTests(unittest.TestCase):
    def setUp(self):
        self.app = FastAPI()
        self.app.include_router(attachments.router)
        self.db = MagicMock()
        self.file = SimpleNamespace(
            object_key="attachments/expense/72/receipt_test.pdf",
            content_type="application/pdf",
            original_filename="สลิป ตุลาคม.pdf",
        )
        self.db.query.return_value.filter.return_value.first.return_value = self.file
        self.app.dependency_overrides[get_db] = lambda: self.db
        self.app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(role="super_admin")
        self.client = TestClient(self.app)
        self.storage = MagicMock()
        self.storage.generate_presigned_url.return_value = "https://storage.example/private-signed"
        self.patcher = patch.object(attachments, "_get_r2_client", return_value=self.storage)
        self.patcher.start()
        self.addCleanup(self.patcher.stop)
        self.path = f"/api/attachments/{uuid.uuid4()}/view-url"

    def tearDown(self):
        self.db.commit.assert_not_called()
        self.db.add.assert_not_called()
        self.db.delete.assert_not_called()

    def test_private_file_without_public_base(self):
        with patch.dict('os.environ', {'R2_PUBLIC_URL': ''}):
            result = self.client.get(self.path)
        self.assertEqual(result.status_code, 200)
        self.assertEqual(result.headers['cache-control'], 'no-store')
        self.assertEqual(result.json()['expires_in'], 300)
        args = self.storage.generate_presigned_url.call_args.kwargs
        self.assertEqual(args['Params']['Key'], self.file.object_key)
        self.assertEqual(args['Params']['ResponseContentType'], 'application/pdf')
        self.assertIn("filename*=UTF-8''%", args['Params']['ResponseContentDisposition'])
        self.storage.head_object.assert_called_once()

    def test_accounting_allowed(self):
        self.app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(role="accounting")
        self.assertEqual(self.client.get(self.path).status_code, 200)

    def test_resident_denied_before_storage(self):
        self.app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(role="resident")
        self.assertEqual(self.client.get(self.path).status_code, 403)
        self.storage.head_object.assert_not_called()

    def test_anonymous_denied(self):
        del self.app.dependency_overrides[get_current_user]
        self.assertEqual(self.client.get(self.path).status_code, 401)
        self.storage.head_object.assert_not_called()

    def test_missing_or_soft_deleted(self):
        self.db.query.return_value.filter.return_value.first.return_value = None
        self.assertEqual(self.client.get(self.path).status_code, 404)
        self.storage.head_object.assert_not_called()
        filters = self.db.query.return_value.filter.call_args.args
        self.assertIn('is_deleted = false', str(filters[1]))

    def test_missing_storage_object(self):
        self.storage.head_object.side_effect = ClientError({'Error': {'Code': '404'}}, 'HeadObject')
        self.assertEqual(self.client.get(self.path).status_code, 404)
        self.storage.generate_presigned_url.assert_not_called()

    def test_storage_failure_does_not_leak_details(self):
        self.storage.head_object.side_effect = EndpointConnectionError(endpoint_url='https://private-storage')
        result = self.client.get(self.path)
        self.assertEqual(result.status_code, 502)
        self.assertNotIn('private-storage', result.text)

    def test_invalid_id(self):
        self.assertEqual(self.client.get('/api/attachments/not-a-uuid/view-url').status_code, 422)

    def test_list_without_trailing_slash_does_not_redirect(self):
        self.db.query.return_value.filter.return_value.order_by.return_value.all.return_value = []
        for path in ['/api/attachments', '/api/attachments/']:
            result = self.client.get(path, params={'entity_type': 'EXPENSE', 'entity_id': 72}, follow_redirects=False)
            self.assertEqual(result.status_code, 200)
            self.assertEqual(result.json(), [])


if __name__ == '__main__':
    unittest.main()
