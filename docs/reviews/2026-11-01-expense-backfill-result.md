# ผลลงรายจ่ายย้อนหลัง — 1 พฤศจิกายน 2569

ผู้ใช้อนุมัติให้จัดการ production และตามใบเสร็จมาแนบภายหลัง พร้อมให้ระบุรายการค้างใน Excel. บันทึกเสร็จและอ่านกลับจาก production เวลา **21:06:03 น. ประเทศไทย**

## ผลลัพธ์

- เพิ่ม **45 Expense (ID 22–66)** และ 45 allocations จากเงินออกเดิม 40 แถว รวม **486,217.94 บาท** ใน transaction เดียว
- รวมรายจ่ายในระบบ **66 รายการ PAID / 689,370.13 บาท** ตรงเงินออกทั้ง 59 แถว; ไม่มีเงินออกใน Statement ชุดม.ค.–ต.ค.ที่ยังไม่จัดสรร
- แยกโอนรวม 32,834.32 เป็น 5 หมวด; ค่าน้ำ 8,781.70 เป็นบิลมิ.ย.3,218.13 และก.ค.5,563.57. งวดน้ำใช้ PWA โดยระบุข้อแตกต่างจาก memo/คำยืนยันรวมเดิม
- เพิ่ม vendor ผู้รับตามสลิป 4 รายสำหรับงานครั้งคราว/เบิกคืน; ไม่ใช้ Test Vendor. ผู้รับเงินเบิกคืนไม่ถูกอ้างว่าเป็นผู้ให้บริการ
- รายจ่าย/allocationsเดิมไม่เปลี่ยน. ไม่สร้างกวาดใบไม้เม.ย.เพราะผู้ใช้ยืนยันไม่มีงาน. กวาดพ.ค.บันทึกเฉพาะ 4,000 ที่จ่ายจริง ไม่สมมติยอดค้างเพิ่ม
- `created_by_user_id=NULL` สำหรับ controlled owner-authorized backfill; notes ระบุ batch `EXP-BACKFILL-20261101/NN`, งวด, วันที่, แหล่งข้อมูลและสถานะหลักฐาน ไม่สวมตัวเป็น admin คนใด
- รายเดือนที่มีเพียงงวดใช้สิ้นเดือนตามแนวทางข้อมูลเดิม; PWAใช้วันใบเสร็จในงวด ยกเว้นมิ.ย.รับรู้สิ้นมิ.ย.และจ่ายก.ค.; งานตัดหญ้าไม่มีวันบริการใช้วันจ่ายและระบุในnotes. ยังรอใบเสร็จยืนยันรายละเอียด

## การตรวจและขอบเขต

- Full PostgreSQL backup ก่อน/หลัง และ restore ลง isolated localhost ผ่าน26ตาราง/hash. ไม่มีการ restore ทับproduction
- ซ้อม rollback กลางชุด, duplicate guard, source fingerprint/stale guard, ตรวจ period lock และ bank capacity, SQLตรวจยอดทั้งแถวและรวม; รักษาแถวเดิมครบ
- Productionเขียนด้วยSQLparameterizedในserializable transaction ล็อกexpenses/allocations/vendors/period snapshotsและbank40แถว. มี precommit journal และบันทึกผล commit
- เปลี่ยนเฉพาะ expenses, expense_bank_allocations, vendors; อีก23ตาราง hashเดิม. ไม่แก้Statement, PayIn, บิลลูกบ้าน, R2, schema, env หรือ deploy
- อ่านกลับ production ยืนยัน66PAID/66allocations. ทดสอบread handlersจริงของExpense/reconciliationบนสำเนาหลังrestoreได้ผลเดียวกัน; ไม่ได้อ้างว่าได้กดUIหรือทดสอบHTTPครบ
- Excel8ชีตตรวจcacheสูตรและIDครบ66, ยอดเหลือ0สตางค์, พบหลักฐานสลิป58/59bank. ปิดcontainerซ้อมแล้ว

## หลักฐานรอแนบ

- ไม่อัปโหลด attachment ในรอบนี้. อ่านproductionล่าสุดพบไฟล์แนบ EXPENSE ที่active **0** (ไม่ใช้จำนวนแถวรวมที่อาจเป็นsoft-deletedเป็นหลักฐานว่าแนบแล้ว)
- มี PWA11งวดในไฟล์ส่วนตัวพร้อมนำไปแนบ. อีก55รายจ่ายระบุรอรวบรวมใบเสร็จ/ใบรับเงิน
- สระงวดส.ค.6,500 จ่าย30ก.ย.17:44ลงตามStatementและคำยืนยันผู้ใช้; ยังรอสลิปตรงวัน (ไฟล์ที่ชื่อ30ก.ย.เป็น15ต.ค.ซ้ำ)
- งวดต.ค.อีก5หมวดยังไม่ทราบนอกเหนือจากน้ำ; คำอธิบายปีID8/19เดิมยังเก็บไว้รอแก้แยก ไม่เปลี่ยนประวัติในรอบนี้

Private evidence: `C:\Users\sanch\moobaan-db-backups\20261101-expense-review\production-posting`

Workbook: `C:\Users\sanch\moobaan-db-backups\20261101-expense-review\outputs\20261101-expense-comparison\expense-comparison-2026.xlsx` — ชีต **ติดตามหลักฐาน** มีExpenseID66แถว แยกมีสลิป/มีใบเสร็จ/ยังไม่แนบ. ต้องแนบกับIDเดิม ไม่สร้างรายจ่ายซ้ำ

**ห้ามรันexecutorซ้ำหรือrestorebackupเก่าทับรายการใหม่.** เอกสารยังไม่commit/push
