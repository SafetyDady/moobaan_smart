## 2026-12-02 — แก้เปิดไฟล์แนบ Expense72 บนLocalแล้ว รออนุมัติrelease

สาเหตุ: attachment API public_urlว่างและExpensesV2ซ่อนปุ่มหากไม่มีค่า. แก้เป็นGET /api/attachments/{uuid}/view-url ตรวจสิทธิ์super_admin/accountingเดิม, exclude soft-deleted, HEADไฟล์R2แล้วออกGET URLอายุ300วินาที cache no-store. ใช้object_keyจากDBไม่รับkeyจากผู้ใช้. ไม่มีwrite/commit/schema/env change. หน้าExpensesV2เปิดแท็บจากclickแล้วเรียกผ่านapiClientรองรับrefreshcookie, แสดงชื่อoriginal_filenameและerrorภาษาไทย.

ทดสอบ unittest test_attachment_view_url 8กรณีผ่าน: admin/accounting, anonymous/resident denied, soft-delete/missing, storage outage, invalidUUID. Node VM handler 4กรณีผ่าน: success/404/502/popup blocked (ไม่ใช่browser E2E). Frontend buildผ่านพร้อมwarningsขนาดbundleและBrowserslistเดิม. git diff --checkผ่าน. Productionอ่านอย่างเดียว Expense72และallocationตรงsnapshotก่อนแนบ ไม่มีเปลี่ยนการเงิน.

ยังไม่commit/push/deploy; ยังไม่ได้ทดสอบR2จริงผ่านendpointใหม่นี้หรือเปิดจากหน้าเว็บproduction. หลังownerอนุมัติ/Claude Codeรีวิวจึงrelease backend+frontendและตรวจ#72จริงก่อนปิดงาน. Excelคงหมายเหตุลิงก์ยังไม่พร้อมจนกว่าจะยืนยันproduction. ไม่ควรแก้R2_PUBLIC_URLหรือเปิดpublicbucketเพื่อเลี่ยงการตรวจสิทธิ์.


## 2026-12-02 — ปิดงานลิงก์สลิป Expense72 บนProductionแล้ว

Ownerอนุมัติcommit/push. เผยแพร่39f9515(authenticated signed view URL) และ1894baf(fixรายการไฟล์แนบผ่านVercel). GitHubcommitstatusทั้งVercel/Railwayสำเร็จ. พบเพิ่มเติมว่า /api/attachments/ ผ่านVercelคืนHTML200 จึงเปลี่ยนfrontendเป็นไม่มีslashท้ายและbackendรองรับทั้งสองแบบไม่redirect.

ทดสอบbackend9กรณีผ่าน, frontend handler4กรณีผ่าน, frontend buildผ่าน. APIproductionออกURLได้และดาวน์โหลดPDF231619bytes SHA256ตรงต้นฉบับ. เปิดChrome production /admin/expenses กรองจาก1ต.ค. เปิดExpense72 เห็นชื่อPDFและปุ่มเปิด คลิกแล้วแท็บPDFแสดงสลิปK BIZจริงยอด10,090 วันที่20/11/2026 13:40 refTRTS261120196164845 memoตุลาคม2569. จึงปิดข้อเปิดไฟล์ไม่ได้แล้ว.

เทียบfingerprintก่อนpushกับหลังdeployและทดสอบUI: ทั้ง26ตารางpublicเหมือนเดิมทุกแถว (changed_tables=[]), รวม72PAID760,029.30บาท. ไม่มีschema/env/bucketpermission/การเงินเปลี่ยน. ไม่อัปโหลดซ้ำ. Excelไฟล์เดิมอัปเดตสถานะExpense72แนบแล้วและเปิดจากProductionได้; ใบรับเงินผู้ให้บริการยังรอ. หลักฐานprivate view-release-before/api-verified/final.private.json. Contextผลปิดงานรอบนี้อยู่Local; โค้ดบนorigin/masterคือ1894baf.
