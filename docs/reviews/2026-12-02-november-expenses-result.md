# ผลลงรายจ่ายเงินออกพฤศจิกายน 2569

## ลงรายจ่ายพฤศจิกายน Production สำเร็จ — 2 ธ.ค. 2026

- Owner ยืนยันค่าสระและค่ากวาดใบไม้เป็นงวดตุลาคม และอนุมัติลงครบ6รายการแล้ว เพิ่ม Expense67–72 รวม70,659.17บาท พร้อม6allocationsตรงStatement. รวมระบบ72 PAID /760,029.30บาท เงินออกพฤศจิกายนยังไม่ผูกเหลือ0บาท
- ID67ขยะ4,500 /68สระ6,500 /69รปภ38,814.32 /70ไฟ6,305.36 /72กวาดใบไม้10,090 เป็นงวดต.ค.; ID71น้ำ4,449.49 เป็นงวดพ.ย.ตามPWA WE1112/699020956. กวาดใบไม้ใช้vendor14ปุ้ยคนกวาดใบไม้. Paid datesตามStatementไทย; expense datesต.ค.31 ยกเว้นน้ำพ.ย.11ตามใบเสร็จ
- เก็บnotesแก้ความเข้าใจmemoสระ/น้ำตามownerและPWA; สลิปกวาดใบไม้ยังรอแนบ. หลักฐานทั้งหมดต้องแนบกับExpenseเดิม ห้ามลงซ้ำ. ยังไม่ได้อัปเดตExcelรอบนี้
- สำรองก่อน/หลังและrestoreตรวจ26ตารางผ่าน; ซ้อมrollback/duplicateผ่าน; อ่านProductionกลับตรง6แถว/ยอด/ผู้รับ/วัน/allocations. เปลี่ยนเฉพาะexpensesและexpense_bank_allocations อีก24ตารางและรายการเดิมคงเดิม. ไม่แก้app/schema/env ไม่commit/push/deploy
- หลักฐานส่วนตัว: C:/Users/sanch/moobaan-db-backups/20261202-nov-expense-review/posting (plan, backups, rehearsal, precommit, applied, production-verified). ห้ามรันpost_nov.py applyซ้ำ หรือrestorebackupเก่าทับProduction
