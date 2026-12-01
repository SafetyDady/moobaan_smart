## 2026-12-02 — แก้เปิดไฟล์แนบ Expense72 บนLocalแล้ว รออนุมัติrelease

สาเหตุ: attachment API public_urlว่างและExpensesV2ซ่อนปุ่มหากไม่มีค่า. แก้เป็นGET /api/attachments/{uuid}/view-url ตรวจสิทธิ์super_admin/accountingเดิม, exclude soft-deleted, HEADไฟล์R2แล้วออกGET URLอายุ300วินาที cache no-store. ใช้object_keyจากDBไม่รับkeyจากผู้ใช้. ไม่มีwrite/commit/schema/env change. หน้าExpensesV2เปิดแท็บจากclickแล้วเรียกผ่านapiClientรองรับrefreshcookie, แสดงชื่อoriginal_filenameและerrorภาษาไทย.

ทดสอบ unittest test_attachment_view_url 8กรณีผ่าน: admin/accounting, anonymous/resident denied, soft-delete/missing, storage outage, invalidUUID. Node VM handler 4กรณีผ่าน: success/404/502/popup blocked (ไม่ใช่browser E2E). Frontend buildผ่านพร้อมwarningsขนาดbundleและBrowserslistเดิม. git diff --checkผ่าน. Productionอ่านอย่างเดียว Expense72และallocationตรงsnapshotก่อนแนบ ไม่มีเปลี่ยนการเงิน.

ยังไม่commit/push/deploy; ยังไม่ได้ทดสอบR2จริงผ่านendpointใหม่นี้หรือเปิดจากหน้าเว็บproduction. หลังownerอนุมัติ/Claude Codeรีวิวจึงrelease backend+frontendและตรวจ#72จริงก่อนปิดงาน. Excelคงหมายเหตุลิงก์ยังไม่พร้อมจนกว่าจะยืนยันproduction. ไม่ควรแก้R2_PUBLIC_URLหรือเปิดpublicbucketเพื่อเลี่ยงการตรวจสิทธิ์.
