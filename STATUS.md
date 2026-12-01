# STATUS — moobaan_smart (อ่านก่อนเริ่ม | สำหรับ Claude + AI ตัวอื่น)

**อัปเดตล่าสุด:** 2026-12-02
**สถานะรวม:** 🟢 active deployed (Vercel `moobaan-smart` / Railway backend) — อยู่ใน maintenance + เพิ่ม feature ย่อย
**หลักนำทาง:** ของที่ deploy แล้ว **ห้ามพัง** · owner รีวิว + deploy เอง อย่า push/commit โดยไม่ถาม

## สถานะส่งต่องานล่าสุด — 2 ธ.ค. 2026

- **งานปัจจุบันเสร็จแล้ว:** Production มี 72 รายจ่าย รวม 760,029.30 บาท ตามผลตรวจล่าสุด; เงินออกพฤศจิกายน 6 รายการรวม 70,659.17 บาท ลงและจับคู่ครบ Expense #67–72 แนบสลิปครบรายการละ 1 ไฟล์ ตรวจดาวน์โหลดตรงต้นฉบับ ข้อมูลการเงินไม่เปลี่ยนจากการแนบไฟล์
- **ลิงก์สลิปแก้และ deploy แล้ว:** `39f9515` และ `1894baf`; เปิด PDF จากหน้า Expense #72 บน Production จริงผ่านแล้ว ดู [ผลแก้ลิงก์](docs/reviews/2026-12-02-expense-attachment-view-fix.md) และ [ผลแนบครบหกสลิป](docs/reviews/2026-12-02-november-slip-attachments-result.md) ไม่ทำงานนี้ซ้ำ
- **Excel ตรงกับผล Production ล่าสุดแล้ว:** `C:/Users/sanch/moobaan-db-backups/20261101-expense-review/outputs/20261101-expense-comparison/expense-comparison-2026.xlsx` แยกสถานะแนบสลิปจากใบรับเงินผู้ให้บริการ/PWA ที่ยังต้องตามหรือแนบเพิ่มเติม
- **งานถัดไป — รอข้อมูลจาก owner:** owner ตั้งใจนำบัญชีเก่าย้อนหลังประมาณ 6 ปีมาตรวจเชื่อมกับยอดปัจจุบัน แต่จะส่ง Folder และไฟล์ภายหลัง แล้วจึงร่วมกันวางแผน ยังไม่ได้ระบุช่วงเริ่ม–สิ้นสุดที่แน่นอน ยอดยกมา หรือวิธีนำเข้าที่อนุมัติ
- **เมื่อได้รับไฟล์:** สำรวจชนิดเอกสารและช่วงปี ตรวจความครบของ Statement/หลักฐาน และรายการซ้ำกับ Production แล้วเสนอแผนตรวจยอดต่อเนื่องและจุดเชื่อมให้ owner พิจารณา แนวคิดทำทีละปีและทดลองบนสำเนายังเป็นข้อเสนอ ไม่ใช่แผนที่อนุมัติแล้ว
- **ขอบเขตตอนนี้:** รอ Folder/ไฟล์ ไม่เริ่มนำเข้าบัญชีย้อนหลัง ไม่สร้างหรือแก้ยอดยกมา ไม่ปรับยอดให้ตรงโดยไม่มีหลักฐาน และไม่แก้ Production สำหรับงานใหม่ การอนุมัติลงรายจ่าย/แนบสลิป/เผยแพร่โค้ดรอบก่อนเป็นคนละขอบเขต
- Owner อนุมัติ commit/push Context และรายงานอ้างอิงวันที่ 2 ธ.ค. 2026; ขอบเขตการเผยแพร่เป็นเอกสารเท่านั้น ไม่เปลี่ยนโค้ดหรือเขียนข้อมูล Production งานบัญชีย้อนหลังยังรอ Folder/ไฟล์จาก owner

> หัวข้อด้านล่างเป็นประวัติตามเวลาทำงาน ข้อความเก่าว่า “ยังรอสลิป/เปิดลิงก์ไม่ได้/ยังไม่อัปเดต Excel” ให้ยึดผลปิดงานด้านบนและรายงานล่าสุด ไม่ทำรายการซ้ำ


## ลงรายจ่ายพฤศจิกายน Production สำเร็จ — 2 ธ.ค. 2026

- Owner ยืนยันค่าสระและค่ากวาดใบไม้เป็นงวดตุลาคม และอนุมัติลงครบ6รายการแล้ว เพิ่ม Expense67–72 รวม70,659.17บาท พร้อม6allocationsตรงStatement. รวมระบบ72 PAID /760,029.30บาท เงินออกพฤศจิกายนยังไม่ผูกเหลือ0บาท
- ID67ขยะ4,500 /68สระ6,500 /69รปภ38,814.32 /70ไฟ6,305.36 /72กวาดใบไม้10,090 เป็นงวดต.ค.; ID71น้ำ4,449.49 เป็นงวดพ.ย.ตามPWA WE1112/699020956. กวาดใบไม้ใช้vendor14ปุ้ยคนกวาดใบไม้. Paid datesตามStatementไทย; expense datesต.ค.31 ยกเว้นน้ำพ.ย.11ตามใบเสร็จ
- เก็บnotesแก้ความเข้าใจmemoสระ/น้ำตามownerและPWA; สลิปกวาดใบไม้ยังรอแนบ. หลักฐานทั้งหมดต้องแนบกับExpenseเดิม ห้ามลงซ้ำ. ยังไม่ได้อัปเดตExcelรอบนี้
- สำรองก่อน/หลังและrestoreตรวจ26ตารางผ่าน; ซ้อมrollback/duplicateผ่าน; อ่านProductionกลับตรง6แถว/ยอด/ผู้รับ/วัน/allocations. เปลี่ยนเฉพาะexpensesและexpense_bank_allocations อีก24ตารางและรายการเดิมคงเดิม. ไม่แก้app/schema/env ไม่commit/push/deploy
- หลักฐานส่วนตัว: C:/Users/sanch/moobaan-db-backups/20261202-nov-expense-review/posting (plan, backups, rehearsal, precommit, applied, production-verified). ห้ามรันpost_nov.py applyซ้ำ หรือrestorebackupเก่าทับProduction


## ลงรายจ่ายย้อนหลัง production แล้ว — รอแนบหลักฐาน (1 พ.ย. 2026)

- Ownerยืนยันกวาดใบไม้ตั้งแต่งวดพ.ค.2569เป็น **ปุ้ยคนกวาดใบไม้**: เปลี่ยนvendorของExpense38/42/50/53/63 (พ.ค.–ก.ย.)ในproductionแล้ว เพิ่มvendorใหม่โดยไม่เปลี่ยนmasterยายเดิม. เก็บauditnotesก่อน/หลัง ยอด/วัน/allocationsเดิม, backuprestoreและrollbacktestผ่าน อ่านกลับตรง5แถว. Excelอัปเดตผู้รับและnotesแล้ว งวดก่อนพ.ค.คงผู้รับเดิม

- **ผลล่าสุด21:06น.ไทย:** ownerอนุมัติลงก่อนตามใบเสร็จภายหลัง เพิ่ม45Expense ID22–66/45allocationsจาก40bankรวม486,217.94บาท. รวม66PAID689,370.13บาทตรง59bank เงินออกไม่ผูก0บาท. รายการเดิมคงเดิม เพิ่มvendorตามผู้รับจริง4ราย; ไม่มีapp/schema/env/deploychange
- Fullbackupก่อน/หลังrestore26ตารางผ่าน ซ้อมrollback/duplicate, lock/stale/capacity/periodchecks และproductionreadbackผ่าน; readhandlers Expense/reconciliationบนสำเนาหลังแก้ตรง66PAID. เปลี่ยน3ตารางอีก23คงเดิม. [รายงานผล](docs/reviews/2026-11-01-expense-backfill-result.md)
- Excel8ชีตอัปเดตยอดproductionและ **ติดตามหลักฐาน** ครบ66ExpenseID: PWAมี11งวดรอแนบ อีก55รายจ่ายรอรวบรวมใบเสร็จ; activeattachmentEXPENSEล่าสุด0. สระ6500จ่าย30ก.ย.ยังรอสลิปตรง แต่ลงตามStatement/ownerอนุมัติแล้ว. กวาดเม.ย.ไม่มีงานไม่สร้างexpense; พ.ค.ลง4000จริงพร้อมnotesรอยืนยันเต็ม/บางส่วน. ห้ามลงซ้ำหรือrestorebackupเก่าทับ

> รายการด้านล่างเป็นประวัติการตรวจและคำยืนยันก่อนบันทึก ให้ยึดผลproductionด้านบนเป็นสถานะล่าสุด

- ผลใหม่จากGmail PWA e-Tax: 10อีเมล13PDF=11เลขใบเสร็จไม่ซ้ำ ครบธ.ค.68–ต.ค.69. ต้องปรับการตีความงวดน้ำเดิม: โอน8781.70=บิลมิ.ย.3218.13+ก.ค.5563.57; น้ำ5798.12ในโอนรวม24ส.ค.เป็นบิลส.ค. (ขัดงวดก.ค.ที่ownerแจ้งรวม); โอน30ก.ย.5504.94เป็นบิลก.ย.; โอน15ต.ค.4508.12เป็นบิลต.ค. จึงค่าน้ำต.ค.ไม่ขาดแล้ว. Excel7ชีตแยกหลักฐานใหม่และข้อขัดแย้ง เก็บPDFprivate gmail-pwa ยังไม่แก้production

- ปิดข้อกวาดใบไม้เม.ย.: ownerยืนยันไม่มีการทำงาน จึงไม่มีค่าใช้จ่าย ไม่ต้องสร้างexpense. ตรวจBillingPWA7PDFล่าสุดเป็นปี2568จำนวน6ใบ(เม.ย.–ก.ย.) และเม.ย.2569หนึ่งใบW312-49-04761ยอด1264.74ตรงStatement21เม.ย. อย่านำบิลปี2568มาแทนงวด2569แม้ยอดตรง; ยังไม่พบบิลประปาปี2569เดือนอื่นในโฟลเดอร์นี้. Excelแก้เม.ย.ไม่มีงานแล้ว

- ตรวจproductionสด20:51น.ไทยเทียบงวดประจำ6หมวดแล้ว: 21expense203152.19และ59debit/allocationsเหมือนเดิม; ธ.ค.68–ก.พ.69ครบ6หมวดในระบบ มี.ค.ลงเฉพาะน้ำ อีก5หมวดรอลง. ช่องว่างที่ต้องถามเพิ่มคือกวาดใบไม้งวดเม.ย.ไม่พบ, พ.ค.4000ยืนยันเต็ม/บางส่วน, สระงวดส.ค.6500ขาดสลิปตรง, งวดต.ค.ยังไม่มีข้อมูลทั้ง6หมวดและอาจจ่ายพ.ย.ตามรอบ. ID8/19คำอธิบายปี68ขัดexpense_date2569. เพิ่มชีตค่าใช้จ่ายประจำในExcel6ชีต ไม่แก้production

- ปิดข้อรอแจกแจง24ส.ค.แล้ว: ownerยืนยันทั้ง5หมวดเป็นกรกฎาคม2569 ขยะ4500 สระ6500 กวาดใบไม้9840 ไฟ6196.20 น้ำ5798.12 รวม32834.32ตรงยอดโอน. Excelเพิ่มตารางแจกแจงและสูตรผลต่าง0 โดยแยกวันจ่าย24ส.ค.จากงวดก.ค.; ยังไม่ลงproduction. เหลือสลิปตรง30ก.ย.6500ที่ต้องตาม

- ล่าสุด: ownerยืนยัน6500บาท30ก.ย.เป็นงวดสิงหาคม2569 (ยังไม่ใช่สลิปตรงวัน); พบสลิป18มี.ค.250บาท12:38memoค่าซ่อมคอมพ์ตรงแล้ว ปิดการตามหลักฐานรายการนี้ ไม่ลงซ้ำ. รอownerแจกแจงยอด24ส.ค.32,834.32. ทะเบียน446ไฟล์ หลักฐานตรง58/59bank; Excelอัปเดต ยอด/productionเดิมไม่เปลี่ยน

- ล่าสุดรอบเพิ่มอีก2ไฟล์: ค่าไฟ30ก.ย.6,297.30ตรง แต่ไฟล์ชื่อ20260930ค่าดูแลสระน้ำจริงเป็น15ต.ค.15:20เลขTRTS261015961263536ซ้ำสลิปต.ค.เดิม. ดังนั้น30ก.ย.พบ6/7แถว69,706.56บาท ยังรอสลิป30ก.ย.17:44ยอด6,500บาท. รวม445ไฟล์ พบหลักฐาน57/59แถว (39/40แถวรอลง); Excelอัปเดต ไม่มีproductionwrite

- ผลล่าสุดหลังownerเพิ่มสลิป30ก.ย.: พบ5ไฟล์ใหม่รวม63,409.26บาท ตรงStatement5แถว เหลือ30ก.ย.17:44สองยอด6,297.30และ6,500บาทรวม12,797.30ยังไม่พบคู่หลักฐาน. โฟลเดอร์443ไฟล์; รวมพบหลักฐาน56/59แถว (ค้างลงมีหลักฐาน38/40แถว). Excelอัปเดตแล้ว ยอดระบบไม่เปลี่ยน ยังไม่ได้ลงรายจ่าย

- Ownerอนุญาตแก้ชื่อไฟล์วันที่ผิด: เปลี่ยน6ไฟล์ที่ตรวจวันทำธุรกรรมจากภาพแล้ว ตรวจSHA256ก่อน–หลังตรงทุกไฟล์ เก็บชื่อเดิม/ใหม่ที่private `rename-verified-20261101.json` พร้อมcompletionlog. Excelเดิมอัปเดตชื่อ/pathแล้วและสำรองฉบับก่อนrename; ไม่เปลี่ยนเนื้อหาหรือข้อมูลproduction

- เทียบโฟลเดอร์ `OneDrive\MakMaiLeelawadee\Transuction` 438ไฟล์ (อ่านครบ; OCR216ไฟล์/225หน้า) กับStatement59แถว689,370.13บาท พบคู่วันเวลาไทย+ยอด51แถว. จาก40แถวที่ยังไม่ผูก พบหลักฐาน33แถว410,011.38บาท; อีก7แถว30ก.ย.76,206.56บาทยังไม่พบคู่หลักฐาน. รายการ18มี.ค.250บาทลงแล้วแต่ยังไม่พบคู่หลักฐานเช่นกัน ไม่ยืนยันความแท้สลิปด้วยOCR
- ต้องกันซ้ำสลิป15มิ.ย.38,814.32บาทสองชื่อไฟล์เลขอ้างอิงเดียวกัน; แจกแจงยอดโอนรวม24ส.ค.32,834.32บาท5หมวด; ชื่อไฟล์บางรายการผิดปี/เดือน/หมวด. Excel5ชีตพร้อมทะเบียนไฟล์และรายจ่ายเดิมที่ `C:\Users\sanch\moobaan-db-backups\20261101-expense-review\outputs\20261101-expense-comparison\expense-comparison-2026.xlsx`. ตรวจยอดสูตรและไฟล์ส่งออกผ่าน ยังไม่ลง/แก้/จับคู่productionและไม่commit/push

- Owner ขอให้ตรวจส่วนรายจ่าย; อ่านproductionแบบREPEATABLE READ READ ONLYและโค้ดหน้าที่ใช้งานจริง ExpensesV2/expense-reconciliation. พบ21รายจ่ายสถานะPAIDรวม203,152.19บาท จับคู่เงินออกStatementม.ค.–มี.ค.ครบ ไม่ใช่ฐานรายจ่ายว่าง
- Statementเม.ย.–ต.ค.มีเงินออกยังไม่จัดสรร40แถวรวม486,217.94บาท ต้องตรวจใบแจ้งหนี้/ใบเสร็จ/ผู้รับและประเภทเงินออกก่อนลงบัญชี ไม่อนุมานว่า40แถวต้องเป็น40ค่าใช้จ่าย. มีvendor9รายและเอกสารแนบEXPENSE2ไฟล์อยู่รายการเดียว
- แนะนำเริ่มเม.ย.และใช้รายจ่ายเดิมกันซ้ำ แยกexpense_date(วันที่เกิดค่าใช้จ่าย)จากpaid_date(วันเงินจริงออก). รอบนี้ยังไม่ได้สร้าง/แก้/จับคู่รายจ่ายหรือproductionwrite หลักฐานprivate `C:\Users\sanch\moobaan-db-backups\20261101-expense-review`

## งานล่าสุด — แก้รับยอดผิดบ้าน 28/147 → 28/127 เสร็จแล้ว

- Owner อนุมัติ “นายดำเนินการได้เลย”; แก้productionและตรวจ19:57:52น.ไทย 1พ.ย.2026: PayIn390–393 รวม2,400บาทย้ายไป28/127 บัญชีรับ361–364คงไว้เป็นREVERSEDและสร้าง365–368ที่บ้านถูกต้อง Statement/ยอด/เวลา/รูปเดิมไม่เปลี่ยน ไม่มีapp/schema/env/deploychange
- ผลบิลม.ค.–ต.ค.: **28/127รับ/ชำระ5,400 ค้างตุลาคม600บาท; 28/147รับ/ชำระ4,800 ค้างกันยายน–ตุลาคม1,200บาท**. เงินรับรวม10,200บาทคงเดิม PayIn379วันที่1พ.ย.คงPENDING ไม่รวมยอดรับและไม่สร้างบิลพ.ย.
- FIFOคงคู่ถูกเดิม10คู่ reverse5คู่ เพิ่ม7คู่ เก็บประวัติเดิม/เหตุผล/journal. อีก155บ้านและ22ตารางไม่เปลี่ยน; backupก่อนและหลังrestoreผ่าน26ตาราง/hashตรง ซ้อมrollback/stale/duplicateและoracleFIFOผ่าน; actual read handlers Admin/residentบนสำเนาหลังแก้ตรงกัน `/ready`databaseok
- รายละเอียดและข้อจำกัด [รายงานผลแก้](docs/reviews/2026-11-01-house28127-misposted-receipts-result.md). Private evidence `C:\Users\sanch\moobaan-db-backups\20261101-house28147-to28127`. ห้ามรันexecutorซ้ำหรือrestorebackupเก่าทับรายการใหม่ เอกสารรอบนี้ยังไม่commit/push

## สถานะ release — PayIn Match Integrity Phase 1: deployed และตรวจหลังเผยแพร่ผ่าน

- **12 ต.ค. 2026 เวลา12:39น.ไทย:** Commit `5467eefe02811c5207efd396892ab5cf0ca4f238` RailwayและVercelSUCCESSตรงrevision; health/ready200, ทั้งสองfrontendโดเมนให้bundleใหม่ (CSSตรงLocalทุกbyte, JSตรงหลังแทนค่าตั้งLINEloginระหว่างLocal/ProductionและnormalizeCRLF). Anonymous GET15จุดรวมPayIn/detail/slip/candidates/invoicesได้401ครบ
- **ตรวจDBหลังdeployแบบread-only:** 26ตารางจำนวนแถว/hashตรงfreshbackupก่อนpushทุกตาราง ไม่มีข้อมูลเปลี่ยน ณ12:39:33น. ไม่ได้ทดลองกดรับเงินจริงเพื่อทดสอบ ผลจำกัดตามเวลาตรวจ ไม่รับรองธุรกรรมในอนาคต. รายงาน releaseด้านล่างเก็บผลและข้อจำกัดครบ

- **12 ต.ค. 2026:** Owner อนุมัติให้ตรวจแล้ว push หากไม่มีข้อบล็อก จึงดำเนินการ release ตามคำอนุมัติล่าสุด ไม่ได้อ้างว่ามีผล Auditor รอบใหม่ ทดสอบซ้ำ backend141 + Chrome11 + build ผ่าน หลักฐาน `C:\Users\sanch\moobaan-local-tests\payin-integrity-20261012`. ใช้ container แยก `moobaan-integrity-release-20261012` พอร์ต55443 เพราะพอร์ต55442มีงานอื่นใช้อยู่
- **Preflight ผ่าน 12:35 น. ไทย:** Railway SUCCESS ที่ `598f2bb` ตรง origin/master, seed/reset flags=false, health/ready/frontend200. DB backup `payin-integrity-release-20261012T053519Z` SHA256 `92822dbf82e594fbea45986f6e2d4b9bd85bd455480b9c1fe7cfb029d7ed01a8` ทดลองกู้คืน Local และเทียบ26ตารางจำนวนแถว/hashครบ ไม่มี production write/migration; backupมีobject keysแต่ไม่รวมbytesรูปR2. รายละเอียด [release report](docs/reviews/2026-10-12-payin-integrity-production-release.md)

### ผล implementation วันที่ 9 ต.ค. (ประวัติก่อนอนุมัติ release)

- **9 ต.ค. 2026:** ลงมือครบตาม owner อนุมัติ ตรวจรายละเอียด/คำสั่งทดสอบใน [PAYIN_MATCH_INTEGRITY_SPEC.md](PAYIN_MATCH_INTEGRITY_SPEC.md) ส่วนผลส่งตรวจท้ายไฟล์ ยังไม่ commit/push/deploy และไม่เชื่อมต่อหรือเขียน production ในรอบ implementation นี้
- ปิดหลักฐานเปลี่ยนแล้ว match ค้าง, reject ไม่ปล่อย match และยอดรับผิดจาก PayIn ครบทั้ง **3 ทางรับเงิน**: PayIn Accept, Confirm & Post, AccountingService/API accept. ใช้ Decimal + ยอด/เวลาจาก Statement และล็อกข้อมูลลำดับเดียวกัน ครอบคลุม save-draft/attach-slip/submit/admin-create/delete/reversal ด้วย ไม่มี migration หรือแก้ FIFO/credit logic
- Admin เปิดดูสลิป/ข้อมูลกรอก/Statement พร้อมกันก่อน Match/Post; โหลดข้อมูลใหม่และส่ง review token ตรวจซ้ำใต้ lock กันใช้หน้าตรวจเก่า token optional สำหรับ API clients เดิม แต่หน้า Admin ใหม่ส่งทุกครั้ง รูปโหลดไม่สำเร็จ/ข้อมูล drift บล็อกยืนยัน
- **ผล Local รอบสุดท้าย:** backend **141 tests ผ่าน** (PostgreSQL114 + unit/export27; integrityใหม่40 รวม12 blocking races); browser **11 scenarios ผ่าน** บนChrome ขนาด1280/390 เวลาเครื่องNew_York/Tokyo ด้วยAPI/สลิปสังเคราะห์และบล็อกremote requests; frontend build ผ่าน; git diff --check ผ่านหลังเก็บ whitespace
- PostgreSQL17 เฉพาะงาน `moobaan-integrity-local-20261009`, loopback55442, DB `moobaan_credit_test`, schemaสุ่มและล้างเฉพาะschemaทดสอบ. หลักฐานlocal `C:\Users\sanch\moobaan-local-tests\payin-integrity-20261009` (backend-results.json, results.json, desktop/mobile/tokyo.png). Browserเป็นmockAPI; HTTP handler testsใช้LocalDBจริง ไม่อ้างว่า browser ต่อDBจริง end-to-end หรือทดสอบSafari/มือถือจริง
- **Local baseline 598f2bb**; f367d88 ในเอกสารมอบงานเดิมเป็นcommitเก่า ได้แก้specแล้ว ก่อนreleaseต้องตรวจdeployedrevisionและfreshbackup/restoreอีกครั้ง ไม่มีการนำbackupเก่ามาทับรายการใหม่
- **งานถัดไปที่ยังไม่อนุมัติ:** Phase2 EasySlip/SlipOK/OCR. Phase1applicationเผยแพร่และตรวจแล้ว ไม่สมัคร/ส่งสลิปภายนอก ยังไม่อ่านความแท้ของรูปเองอัตโนมัติหรือกวาดแก้ประวัติ
- รอบrelease12ต.ค.ปิดLocalVite5176และหยุดcontainerของรอบนี้ที่55443แล้ว เก็บDBrestore/หลักฐานไว้ ไม่หยุดcontainerงานอื่นที่55442
- ปิดLocalVite5176และหยุดเฉพาะcontainerทดสอบของงานนี้หลังจบ เก็บcontainer/หลักฐานไว้ รันทดสอบซ้ำเริ่มด้วย `docker start moobaan-integrity-local-20261009` ไม่ได้หยุดDockerทั้งหมดหรือแตะบริการอื่น

## ผลแก้ล่าสุด — 9 ต.ค. 2026 เวลา 15:42–15:43 ไทย

- **ปิดการแก้บ้าน28/16และ28/67ในproductionแล้ว ตาม owner อนุมัติ:** เงิน600วันที่2มี.ค.10:48/KPLUSเป็น28/67; เงิน600เวลา13:41/TTBเป็น28/16. สลิป106เดิมระบุ28/67/10:48แต่PayInเก็บ13:41และจับคู่ผิด; แก้PayIn106และledger138ให้ตรงStatement10:48 เก็บยอด/บ้าน/สลิป/ประวัติรับเดิมไว้และเพิ่มaudit note พร้อมjournalก่อน–หลัง
- บ้าน28/16รับยอด13:41ผ่านPayInใหม่**363**/ledger**325** (ADMIN_CREATEDจากStatementตามคำยืนยันowner ไม่มีสลิปปลอมหรืออ้างผู้ยื่น/ผู้รับยืนยันรายบุคคล). จัดFIFOย้อนหลัง: เก็บpayments30/93/839; เปลี่ยน218/288/292/798/838เป็นREVERSED ไม่ลบ; เพิ่ม840–845. ม.ค.–ก.ย.รับและชำระ4,800→5,400บาท ค้าง600→0; 28/67รับและชำระ5,400/ค้าง0คงเดิม มีนาคมแสดง10:48
- **สลิปเดือนต.ค.ยังรอตรวจ:** PayIn354ของ28/67 และPayIn362ของ28/16 คงPENDING ไม่ได้นับเป็นยอดรับยืนยันหรือสร้างบิลต.ค.เพิ่ม. ระหว่างเตรียมมี362เข้ามา ตัวตรวจstaleหยุดattemptแรกก่อนเขียน; ทดสอบใหม่บนbaselineที่รวม362ก่อนapplyจริง
- ทดสอบบนPostgreSQL17แยกในDockerผ่าน: rollbackหลังแก้source/เพิ่มreceipt, stale, duplicate, เพดานยอด, source18รายการตรงrawStatement, independentFIFOoracle, ขอบเขตrows/columns และอีก155บ้านไม่เปลี่ยน. หลังcommitตรวจ26ตารางตรงjournal และbackupหลังแก้กู้คืนครบ26ตารางตรงผลcommit
- Actual read-handler checks บนสำเนาที่กู้คืนหลังproductionผ่าน: Admin+residentจริงuser39/38ได้ข้อมูลตรงกัน9บิล/9acceptedpayinsต่อบ้านและรายงานรับเงิน18เดือนรวมสองบ้าน; ไม่ได้ทดสอบผ่านbrowser/HTTPจริงรอบนี้. หลักฐานยอดเงิน/วันที่/rawStatementและสลิปต้นฉบับไม่เปลี่ยน; เปลี่ยนเฉพาะการเชื่อมbank2แถว, PayIn106+ใหม่363, ledger138+ใหม่325, allocation/invoiceที่ระบุ อีก21ตารางไม่เปลี่ยน
- Backupก่อนแก้15:39:51 SHA256 `24257b6e0e3060e16a72913d119f529010c42613d2d87cf3707d7c46487f1c46`; หลังแก้15:43:02 SHA256 `d1eefbf2ba341b7f17af590c50e686fd6dde6be7b4473df0c42306ef72bc6faf`. PostgreSQL custom dumps/restoreผ่าน รวมDBแต่ไม่รวมR2ทั้งหมด; สลิป106เก็บสำเนา+hashแยก. หลักฐานprivate `C:\Users\sanch\moobaan-db-backups\20261009-transfer-02mar1341`
- อุปสรรคเริ่มต้นpg_dumpWindowsถูกApplicationControlบล็อกและlocalPGเดิมหยุด **คลี่คลายด้วยDocker Engineที่เปิดได้และofficialPostgreSQL17container** ไม่เปลี่ยนนโยบายWindows. Snapshotdata-onlyก่อนหน้าไม่ใช่verifiedbackup; ใช้preapply/finaldumpที่กู้คืนผ่านข้างบนแทน
- รายงาน [ผลแก้สองบ้าน](docs/reviews/2026-10-09-house2816-house2867-statement-correction.md). ห้ามรันexecutorซ้ำ/restorebackupเก่าทับข้อมูลใหม่. ไม่มีapp/schema/config change หรือdeploy; contextรอบนี้ยังไม่commit/push. ปิดเฉพาะincidentสองบ้าน ไม่ใช่การรับรองสลิปทุกบ้านหรือแก้กลไกป้องกันจับคู่ผิดทั้งระบบ

## สถานะ release UI — ตรวจหลักฐาน 11 ก.ย. 2026 (ประวัติ)

- **งานตารางใบแจ้งหนี้ลูกบ้านปิดแล้ว:** เจ้าของยืนยัน “OK ใช้ได้แล้ว” หลัง deploy งาน `dbad6bb`; commit เอกสาร `637838a` เป็น baseline ก่อนเผยแพร่การจัด context รอบนี้; รุ่นโค้ดแอปยังคง `dbad6bb`
- **จุดตรวจ production หลังเผยแพร่ UI เวลา 13:06 น.:** `637838ac414a78a9901c6ff3af63cb721952fa99`, Railway `4990adbb-05d4-4568-8970-01c026720825` และ Vercel `8wTv44xGV9UwBKmJ2T322bozDQp3` SUCCESS; ผลตรวจหลัง deploy ล่าสุด 13:06 น. ไทย ไม่ใช่การ query production ใหม่ในรอบจัด context
- ตารางลูกบ้านครบ 5 คอลัมน์บนจอจำลอง 320–768px, ไม่ต้องเลื่อนซ้าย–ขวา, เลื่อนลงได้, หัวตารางตรึง และเปิดที่แถวบนสุด เรียงรอบบิลล่าสุดก่อน; บิลพิเศษใช้ due_date และเสมอกันใช้ id มากก่อน
- สถานะ: ISSUED = ค้างชำระ (slate), PARTIALLY_PAID = ชำระบางส่วน (amber), CREDITED = ลดหนี้แล้ว (sky), PAID = ชำระแล้ว (emerald) ชำระล่าสุดใช้ paid_at จากเวลารับเงินของรายการที่นำมาชำระบิล แสดงเวลาไทย ไม่ใช้ applied_at
- การเรียงหน้าลูกบ้านเป็นการแสดงผลเท่านั้น; API/Admin มีลำดับเริ่มต้นรอบบิลเก่าก่อน ส่วน FIFO การเงินยังรับเงินตาม received_at/id → บิลตาม due_date/id ลูกบ้านไม่เลือกบิล
- ทดสอบ 47 browser checks + 7 native input checks และเปิดหน้า/โหลดใหม่/empty-to-loaded ผ่าน; build ผ่าน เจ้าของยืนยันใช้งานได้ แต่ไม่ได้ระบุเครื่องหรือ browser จึงไม่อ้างว่าทดสอบ Safari/โทรศัพท์ทุกรุ่น
- ผล 13:06: public assets รุ่นใหม่ทั้งสองโดเมน, health/ready 200, anonymous invoice GET 15 รายการตอบ 401; DB 26 ตารางจำนวนแถว/hash ไม่เปลี่ยนจาก backup ก่อน push
- Backup ของ release UI เวลา 13:02 น. ที่ตรวจคืน: `resident-fit-release-20260911T060213Z` เวลา 13:02 น. ไทย, SHA256 `78fede79292fa9be393c8497c3476331fffd5d99171fd99a9a740a0a8b9b5e04`; กู้คืนสำเนา 26 ตารางผ่าน รวม DB/object keys แต่ไม่รวม bytes รูป R2 จุดย้อนกลับ code ของรอบนี้ `2c5922e` ไม่ใช่คำสั่ง restore DB
- การจัด context ผ่าน Auditor และเจ้าของอนุมัติ commit/push แล้ว: รวมเอกสาร 8 ไฟล์พร้อมประวัติ STATUS เดิมครบใน docs/context ไม่มีงาน UI หรือแก้ข้อมูลการเงินที่อนุมัติแล้วค้างอยู่; commit เอกสารนี้ไม่เปลี่ยน application code

รายละเอียด UI: [mobile-fit review](docs/reviews/2026-09-11-resident-invoice-mobile-fit.md)

## งานกระทบยอดที่ปิดแล้ว — ผล ณ เวลาตรวจ ไม่ใช่ยอดสด

- ระบบกระทบยอดอัตโนมัติ deploy แล้วตั้งแต่ 9 ก.ย. (`43a52b7`); การ deploy เองไม่รันกวาดแก้ประวัติ ดู [automatic release](docs/reviews/2026-09-09-automatic-production-release.md)
- Pilot 28/95 และ staged reconciliation 63 บ้าน/14 batches เสร็จแล้ว ยอดที่นำเงินรับเดิมมาชำระเพิ่ม 153,000.24 บาท รายงานรวมรายบ้านตรวจผลต่างตรงกัน; ไม่ใช่เงินเข้าธนาคารใหม่
- 28/30 ปิดการจัดลำดับประวัติแล้ว: ณ 11 ก.ย. 00:32 น. เงินรับ 6,000.30 / ชำระ 5,397.60 / ค้าง 0 / เงินเหลือ 602.70 ดู [รายงาน](docs/reviews/2026-09-11-house2830-reconciliation-result.md)
- 28/56 ปิดประวัติแล้ว และเจ้าของยืนยัน PayIn288 ภายหลัง: ตรวจ 11:01 น. ACCEPTED → ledger291 → payment750 ชำระบิลพฤษภาคม 600 บาท; ค้าง 1,800 (มิ.ย.–ส.ค.) เงินเหลือ 0 ไม่มีสลิปรอตรวจของบ้านนี้ ณ เวลานั้น ดู [รายงาน](docs/reviews/2026-09-11-house2856-reconciliation-result.md)
- Census 157 บ้าน ณ 00:40 น. ผ่านการตรวจลำดับ/เงินเหลือร่วมกับหนี้/ความครบถ้วนหลักฐาน; ไม่ได้สแกนใหม่ทั้งระบบในรอบ context นี้ และไม่ได้หมายความว่าทุกบ้านปลอดหนี้หรือสลิปทั้งหมดผ่านตรวจ
- ห้ามรัน executor/batch ที่เสร็จแล้วซ้ำ และห้าม restore backup เก่าทับรายการใหม่ หลักฐาน Statement และสมาชิกที่แก้ภายหลังต้องคงอยู่

## ประวัติการเตรียมงาน

การเผยแพร่เอกสารรอบจัด context: baseline/rollback `637838a`; สำรอง DB แบบอ่านอย่างเดียว 11 ก.ย. 13:28 น. ไทยที่ `context-docs-release-20260911T062827Z`, SHA256 `bbc6fb734f47bd36231c2079fb5894def573c3438b96ed6bca754a6316b0ff69` และกู้คืนแยกตรวจครบ 26 ตารางผ่าน ผลเผยแพร่ของ commit เอกสารให้ตรวจจาก Git/deployment; ผล 13:06 ด้านบนเป็นหลักฐานของ release UI ที่เสร็จแล้ว

บันทึก “กำลังทำ/ยังไม่ push/รอ deploy” เดิมย้ายไป [ประวัติ STATUS](docs/context/2026-09-11-status-history-before-consolidation.md) โดยเก็บข้อความครบ ใช้สำหรับตามรอยเท่านั้น ห้ามนำสถานะเก่ากลับมาเป็นงานค้าง; KNOWLEDGE-LOG และรายงานที่มีวันที่เป็นบันทึกเหตุการณ์ตามเวลา

## ทำเสร็จแล้ว (ล่าสุด → เก่า)
- `6eacde6` feat(reports): export ใบแจ้งหนี้ตรงหน้าจอ — Excel 11 คอลัมน์ (+ชำระแล้ว/เครดิต/ค้างชำระ/วันครบกำหนด/วันที่ชำระล่าสุด), สถานะไทยจาก canonical, `issue_date` แทน `created_at`, เงินเป็นเซลล์ตัวเลข, เวลาไทย, ปุ่มส่ง filter ปัจจุบัน, PDF ย่อ 8 คอลัมน์ + 8 tests (2026-09-08, deployed + ยืนยันใช้ได้)
- `abbcaa7` fix(invoices): canonical settlement status ที่เดียวใช้ทุกที่ — แก้ "จ่ายครบโชว์เครดิตแล้ว"/"ลดหนี้บางส่วนโชว์ชำระบางส่วน", filter CREDITED ไม่ยิง enum, รวม Decimal เป็น single source, UI เลิกคำนวณเอง + 12 tests (2026-09-08, deployed)
- `44fc26f` fix(credits): ลดหนี้ได้ไม่เกินยอดค้างจริง + serialize credit/payment/FIFO/bank reversal ด้วย row lock, Decimal money, PG suite 20 เคส (2026-09-08, deployed)
- `b645e0e` feat(invoices): เพิ่มคอลัมน์ "วันที่ชำระล่าสุด" (ใช้ `received_at` เวลารับเงินจริง ไม่ใช่ `applied_at`) + payment history แยกเวลารับเงิน/บันทึกเข้าบิล ทุก timestamp เป็นเวลาไทย + eager load กัน N+1 + unit test 7 เคส (2026-09-08, deployed + ยืนยันใช้ได้)
- `fd4951d` fix(bank-statements): แปลงหน้า `/admin/statements` เป็น dark theme (เดิมตัวหนังสือขาวบนขาว มองไม่เห็น) + เติม i18n key ที่หาย `common.view`/`bankStatements.account`/`period` (2026-07-01, deployed Vercel)
- `14c6500` fix(bank-statements): validate month boundary เป็น Asia/Bangkok ไม่ใช่ UTC — แก้บั๊ก import CSV เดือน มิ.ย. ถูก reject ผิด + เพิ่ม regression test (2026-07-01, deployed + ยืนยันใช้ได้)
- จัด context มาตรฐาน 4 ไฟล์ครบ (2026-06-12)
- `bc2313c` docs: เพิ่ม MIGRATION.md + migrate-bundle.ps1 สำหรับย้ายเครื่อง
- `49afdaa` / `3ddb825` fix(payins): กัน NaN/Inf ในค่า amount ทั้งตอน submit และตอน list/get
- `b89d940` revert ปุ่มลบ invoice (กันข้อมูลหาย) หลังเพิ่งเพิ่มใน `659e583`
- `7db5890` feat: เลือกปี/เดือนตอน generate invoice รายเดือนได้

## 🔴 ด่วน — ความปลอดภัย (ดู `RUNBOOK-rotate-secrets.md`)
- [ ] **Rotate คีย์ production ที่หลุดในแชต (2026-06-12):** `SECRET_KEY`, `R2_ACCESS_KEY_ID`+`R2_SECRET_ACCESS_KEY`, `LINE_CHANNEL_SECRET`, `PROD_ADMIN_PASSWORD`
- [ ] **ปิด OTP ให้ขาด (เลิกใช้แล้ว — ค่าใช้จ่าย SMS):** `OTP_PROVIDER=disabled` + ลบ `ALLOW_MOCK_OTP_IN_PROD`/`OTP_*`/`SMSMKT_*` บน Railway (login ลูกบ้าน = LINE OAuth อย่างเดียว)
- [x] **แก้ config เสี่ยงบน Railway:** `PROD_RESET_ADMIN_PASSWORD=false`, `RUN_PROD_SEED=false` — ตรวจล่าสุดก่อน push mobile-fit 2026-09-11: ทั้งคู่ false; คงค่า false ระหว่าง rollback.
- [ ] **แก้ชื่อ R2:** โค้ดอ่าน `R2_PUBLIC_URL` แต่ Railway ตั้ง `R2_PUBLIC_BASE_URL` (ไม่ตรง) → ตั้งให้ตรงกัน
- [ ] หลัง rotate: export env ใหม่จาก dashboard → `secrets.7z` → restore-test

## ค้างอยู่ / ต้องยืนยันแยกจากงาน UI

- รายการความปลอดภัยที่ยังไม่ติ๊กด้านบนคงไว้ เพราะรอบนี้ไม่ได้ตรวจ dashboard/secrets จึงยังยืนยันว่าปิดแล้วไม่ได้
- [ ] Export production env หลัง rotate และ restore-test ของ secrets archive ตามแผนเดิม; ไม่พิมพ์ค่า secret ลง context
- รายการเก่าที่ปิดจากหลักฐาน local ในรอบนี้: venv ใช้งานได้ Python 3.11.9/import SQLAlchemy+psycopg ผ่าน, `AGENTS.md` tracked และตรง `CLAUDE.md`, ไม่มี diff ค้างใน `backend/app/core/config.py`
- ไม่มีบล็อกใหม่ของงาน UI; การแก้ context รอบนี้เป็นเอกสารเท่านั้น; push จะกระตุ้น auto-deploy ตามปกติ แต่ไม่มีการแก้ application code/config/DB

## บริบทอ้างอิง
- GitHub: `SafetyDady/moobaan_smart` · Deploy: Vercel `moobaan-smart` (`app.moobaan.app`)
- รายละเอียดสถาปัตยกรรม: `CLAUDE.md` · การตัดสินใจดีไซน์: `DESIGN.md` · บทเรียน: `KNOWLEDGE-LOG.md`


## 2026-12-02 — ตรวจรายจ่ายพฤศจิกายน (read-only)

Production มี Statement พ.ย. CONFIRMED เงินออก 6 รายการรวม 70,659.17 บาท ยังไม่ผูกรายจ่ายทั้ง 6 รายการ ไม่พบ Expense ที่ expense_date หรือ paid_date ตั้งแต่ 1 พ.ย.; ระบบยังมี 66 รายจ่ายรวม 689,370.13 บาท. เงินออก 10 พ.ย. 4,500 และ 6,500; 19 พ.ย. 38,814.32 / 6,305.36 / 4,449.49; 20 พ.ย. 10,090 บาท (วันเวลาไทย). พบชื่อไฟล์ 20261110/20261119 ห้าไฟล์ระบุงวดตุลาคม แต่ยังไม่ได้อ่านเนื้อหาหรือยืนยันงวดจากใบเสร็จ โดยเฉพาะน้ำอย่ายึดชื่อไฟล์ เพราะงวดตุลาคมมี Expense65 แล้ว. ยอด 10,090 ยังไม่ยืนยันประเภทจากหลักฐาน. รอบนี้ไม่ได้แก้ Production หรือ Excel.


### 2026-12-02 — ตรวจเนื้อหาสลิปพฤศจิกายนและ PWA แล้ว (ยังไม่ลง Production)

- อ่านภาพสลิป 5 ใบ: ยอด/วันเวลาไทยตรง Statement ทั้ง 5 รวม 60,569.17 บาท. ขยะ 4,500 วันที่10พ.ย.19:39 memoตุลาคม refTRTS261110132902416; สระ6,500 วันที่10พ.ย.19:40 memoกันยา69 (ขัดชื่อไฟล์ตุลาคม) refTRTS261110132910630; รปภ38,814.32 วันที่19พ.ย.13:55 memoตุลาคม refTRTS261119189485888; ไฟ6,305.36 วันที่19พ.ย.14:02 memoตุลาคม refTRTS261119189536722; น้ำ4,449.49 วันที่19พ.ย.14:04 memoตุลาคม refTRTS261119189554666. เลขอ้างอิงสลิปไม่ซ้ำกัน แต่การอ่านภาพไม่ใช่การยืนยันธนาคารผ่าน QR/API
- Gmail PWA message1a1cee78c7fd59f8 แนบ WE1112-699020956.pdf: อ่านต้นฉบับครบ1หน้า งวด11/2569 ยอด4,449.49 ใบเสร็จวันที่11พ.ย.2569 เลขผู้ใช้น้ำตรงหลักฐานเดิม. จึงใช้งวดพฤศจิกายน ไม่ใช่ตุลาคมตามmemo/ชื่อไฟล์. เงินออกจากนิติ19พ.ย.โอนให้SANCHAI SAIYO ต้องแยกวันใบเสร็จจากวันเบิกคืน ไม่สร้างจ่ายPWAซ้ำ
- อ่านProductionซ้ำ Expense62ค่าสระกันยายน6,500จ่าย15ต.ค.แล้ว จึงต้องยืนยันงวดสระ10พ.ย.ก่อนลง ไม่ถือว่าจ่ายซ้ำแน่นอน เพราะอาจเขียนmemoผิด. Expense65น้ำตุลาคม4,508.12จ่าย15ต.ค.แยกจากน้ำพฤศจิกายน
- ตรวจทะเบียนทั้ง451ไฟล์ด้วยSHA256เทียบหลักฐานเดิม446: มีเพิ่มเฉพาะ5สลิปข้างต้น ยังไม่พบสลิป20พ.ย.13:40ยอด10,090. ต้องขอสลิปและยืนยันหมวด/งวด; ห้ามเดาจากยอดเท่ารายเดือนก่อน
- หลักฐานส่วนตัวและPWAต้นฉบับเก็บ C:/Users/sanch/moobaan-db-backups/20261202-nov-expense-review. ยังไม่แก้ชื่อไฟล์ ไม่แก้Excel ไม่เขียนProduction. พร้อมเตรียม4รายการ (ขยะ/รปภ/ไฟงวดต.ค.,น้ำงวดพ.ย.); อีก2รายการรอข้อมูล


### 2026-12-02 — Excel อัปเดตตรง Production แล้ว

อัปเดต expense-comparison-2026.xlsx ไฟล์เดิมครบ72Expense รวม760,029.30บาท เทียบ65เงินออก ผูกครบยอดคงเหลือ0. เพิ่มสรุปพฤศจิกายน70,659.17บาท, PWAงวดพฤศจิกายน, ตุลาคมครบ6หมวด, ทะเบียน451ไฟล์. Expense72ค่ากวาดใบไม้10,090บาทผู้รับปุ้ยงวดตุลาคมระบุ “สลิปค่ากวาดใบไม้ยังรอแนบ” ในชีตติดตามหลักฐานและสรุป. ตรวจยอด/IDs/ผู้รับกับProductionทุกแถว สูตรไม่มีerrorและประวัติรายจ่ายเดิมคงเดิม. สำรองExcelก่อนแทนที่ไว้ที่20261202-nov-expense-review/expense-comparison-before-nov-update.xlsx. ไม่แก้Productionรอบนี้.


### 2026-12-02 — พบและตรวจสลิปกวาดใบไม้20พ.ย.แล้ว

ไฟล์20261120ค่ากวาดใบไม้ ตุลาคม2569.pdf ยอด10,090บาท เวลา20พ.ย.2569 13:40 refTRTS261120196164845 memoค่ากวาดใบไม้ตุลาคม2569 ตรงExpense72และStatementจากProductionอ่านล่าสุด. ผู้รับสลิปRATCHANEEPON MOONSAWAT กรุงไทยท้าย2677; ระบบใช้ชื่อปุ้ยตามowner ไม่ได้ยืนยันความสัมพันธ์ชื่อเล่นจากธนาคาร. ปิดสถานะยังไม่พบสลิป แต่ยังไม่มีไฟล์แนบProduction(active0). รอบนี้ตรวจอย่างเดียว ไม่เขียนProduction และExcelยังใช้สถานะรอแนบเดิม. หลักฐานตรวจเก็บprivate sweeper-slip-verified.private.json.


## 2026-12-02 — แนบสลิป Expense72 และอัปเดตExcelแล้ว

Ownerอนุมัติแนบ PDF 20261120ค่ากวาดใบไม้ ตุลาคม2569.pdf. ใช้API presignตามปกติ EXPENSE72/RECEIPT (หมวดไฟล์สำหรับPAID) แล้วPUTไปR2สำเร็จ; attachment42ff93c6-49aa-4af4-a58f-a17d390f3425. อ่านAPI/DBกลับมีactive1รายการ Expenseและallocationเดิมไม่เปลี่ยน. ไม่ใช่การสร้างรายจ่ายใหม่.

ข้อจำกัดที่ยังค้าง: APIคืนpublic_urlว่าง; โค้ดหน้าExpensesแสดงลิงก์เฉพาะเมื่อค่านี้มี. ลิงก์R2publicเดิมตอบ403 จึงยังตรวจดาวน์โหลดไฟล์กลับไม่ได้. อัปโหลดสำเร็จแต่ยังไม่ยืนยันเปิดไฟล์จากหน้าเว็บได้. ไม่แก้env/permission/deployเพื่อแก้ปัญหานี้โดยพลการ. การอ่านRailwayconfigเพื่อตรวจstorageไม่สำเร็จ ไม่ได้แก้ค่าใด.

Excelไฟล์เดิมอัปเดตสถานะExpense72เป็นแนบสลิปแล้ว1ไฟล์ พร้อมระบุลิงก์เปิดไฟล์ยังไม่พร้อม; สลิปไม่แทนใบรับเงินผู้ให้บริการ(ยังรอ). ทะเบียน452ไฟล์, หลักฐานตรง64/65เงินออก, ยอดรวม72รายจ่าย760,029.30บาทคงเดิมและไม่ผูก0บาท. สำรองExcelก่อนแก้แล้ว. หลักฐานprivate attachment72-before/upload/verified.private.json. ห้ามรันattach72.pyซ้ำ; มีไฟล์แนบแล้ว.


## 2026-12-02 — แก้เปิดไฟล์แนบ Expense72 บนLocalแล้ว รออนุมัติrelease

สาเหตุ: attachment API public_urlว่างและExpensesV2ซ่อนปุ่มหากไม่มีค่า. แก้เป็นGET /api/attachments/{uuid}/view-url ตรวจสิทธิ์super_admin/accountingเดิม, exclude soft-deleted, HEADไฟล์R2แล้วออกGET URLอายุ300วินาที cache no-store. ใช้object_keyจากDBไม่รับkeyจากผู้ใช้. ไม่มีwrite/commit/schema/env change. หน้าExpensesV2เปิดแท็บจากclickแล้วเรียกผ่านapiClientรองรับrefreshcookie, แสดงชื่อoriginal_filenameและerrorภาษาไทย.

ทดสอบ unittest test_attachment_view_url 8กรณีผ่าน: admin/accounting, anonymous/resident denied, soft-delete/missing, storage outage, invalidUUID. Node VM handler 4กรณีผ่าน: success/404/502/popup blocked (ไม่ใช่browser E2E). Frontend buildผ่านพร้อมwarningsขนาดbundleและBrowserslistเดิม. git diff --checkผ่าน. Productionอ่านอย่างเดียว Expense72และallocationตรงsnapshotก่อนแนบ ไม่มีเปลี่ยนการเงิน.

ยังไม่commit/push/deploy; ยังไม่ได้ทดสอบR2จริงผ่านendpointใหม่นี้หรือเปิดจากหน้าเว็บproduction. หลังownerอนุมัติ/Claude Codeรีวิวจึงrelease backend+frontendและตรวจ#72จริงก่อนปิดงาน. Excelคงหมายเหตุลิงก์ยังไม่พร้อมจนกว่าจะยืนยันproduction. ไม่ควรแก้R2_PUBLIC_URLหรือเปิดpublicbucketเพื่อเลี่ยงการตรวจสิทธิ์.


## 2026-12-02 — ปิดงานลิงก์สลิป Expense72 บนProductionแล้ว

Ownerอนุมัติcommit/push. เผยแพร่39f9515(authenticated signed view URL) และ1894baf(fixรายการไฟล์แนบผ่านVercel). GitHubcommitstatusทั้งVercel/Railwayสำเร็จ. พบเพิ่มเติมว่า /api/attachments/ ผ่านVercelคืนHTML200 จึงเปลี่ยนfrontendเป็นไม่มีslashท้ายและbackendรองรับทั้งสองแบบไม่redirect.

ทดสอบbackend9กรณีผ่าน, frontend handler4กรณีผ่าน, frontend buildผ่าน. APIproductionออกURLได้และดาวน์โหลดPDF231619bytes SHA256ตรงต้นฉบับ. เปิดChrome production /admin/expenses กรองจาก1ต.ค. เปิดExpense72 เห็นชื่อPDFและปุ่มเปิด คลิกแล้วแท็บPDFแสดงสลิปK BIZจริงยอด10,090 วันที่20/11/2026 13:40 refTRTS261120196164845 memoตุลาคม2569. จึงปิดข้อเปิดไฟล์ไม่ได้แล้ว.

เทียบfingerprintก่อนpushกับหลังdeployและทดสอบUI: ทั้ง26ตารางpublicเหมือนเดิมทุกแถว (changed_tables=[]), รวม72PAID760,029.30บาท. ไม่มีschema/env/bucketpermission/การเงินเปลี่ยน. ไม่อัปโหลดซ้ำ. Excelไฟล์เดิมอัปเดตสถานะExpense72แนบแล้วและเปิดจากProductionได้; ใบรับเงินผู้ให้บริการยังรอ. หลักฐานprivate view-release-before/api-verified/final.private.json. Contextผลปิดงานรอบนี้อยู่Local; โค้ดบนorigin/masterคือ1894baf.


## 2026-12-02 — แนบสลิปเงินออกพฤศจิกายนครบ6รายการแล้ว

Ownerอนุมัติแนบอีก5ใบ. ตรวจไฟล์SHA256ตรงชุดที่อ่านก่อนหน้าและตรวจExpense67–71กับStatementวันเวลาไทย/ยอด/งวด/ผู้รับก่อนแนบ. ใช้Production APIผ่านVercel presign/PUT R2ตามระบบเดิม ประเภทRECEIPTสำหรับPAID (ไฟล์จริงเป็นสลิปโอน ไม่ใช่ใบรับเงินผู้ให้บริการ). เพิ่มเฉพาะ5attachments; 67–72รวมมีactiveรายการละ1ไฟล์. ตรวจview-urlและดาวน์โหลดPDFครบ5ใบ SHA256ตรงต้นฉบับทุกใบ.

เทียบก่อน–หลัง25ตารางอื่นคงเดิม รวมข้อมูลการเงิน/Expense/allocation/Statement; เปลี่ยนเฉพาะattachmentsเพิ่ม5แถว. Excelไฟล์เดิมอัปเดต67–72แนบครบ6รายการ ยอด72รายจ่าย760,029.30บาทและไม่ผูก0บาทคงเดิม. ใบรับเงินผู้ให้บริการยังรอ; PWAต้นฉบับแยกยังไม่แนบในรอบนี้. สระงวดต.ค.ตามowner(สลิปmemoก.ย.คลาดเคลื่อน), น้ำงวดพ.ย.ตามPWA(สลิปmemoต.ค.คลาดเคลื่อน)คงเดิม.

คำตอบเรื่องแก้ผิด: ระบบปัจจุบันป้องกันลบRECEIPTเมื่อexpenseมีbank allocationแล้ว. ไม่รับรองว่าแก้/ลบเองจากUIได้; หากแนบผิดต้องวางแผนแก้เฉพาะรายการ เก็บประวัติ และยืนยันขอบเขตก่อนดำเนินการ ไม่ลบหรือเขียนทับหลักฐานโดยพลการ. ไม่เปลี่ยนbusiness ruleรอบนี้.

หลักฐานส่วนตัว20261202-nov-expense-review/attach67-71: before,แต่ละpresign/verified,complete.private.json. ห้ามรันattach_remaining_nov.pyซ้ำ มีguardและjournalครบ. สำรองExcelก่อนแทนไฟล์. รอบนี้ไม่มีcode/env/schema/deploy/commit/push.
