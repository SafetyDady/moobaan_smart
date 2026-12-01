# ผลแก้รับยอดผิดบ้าน 28/147 → 28/127

Owner อนุมัติ “นายดำเนินการได้เลย” หลังยืนยัน PayIn390–393 ทั้ง4รายการ ยอดรวม2,400บาท เป็นของ28/127 ดำเนินการ production และตรวจผลสำเร็จ **1 พฤศจิกายน 2026 เวลา19:57:52น. ไทย** ไม่มีการแก้โค้ดแอป/schema/env หรือ commit/push/deploy

## ผลบัญชี ณ หลังแก้

บิลที่มีอยู่ ม.ค.–ต.ค.2026 บ้านละ6,000บาท ไม่มีเครดิตลดหนี้ของสองบ้าน:

| บ้าน | รับก่อน → หลัง | ชำระบิลก่อน → หลัง | เงินยังไม่จัดสรรก่อน → หลัง | ค้างก่อน → หลัง |
|---|---:|---:|---:|---:|
| 28/127 | 3,000 → 5,400 | 3,000 → 5,400 | 0 → 0 | 3,000 → 600 |
| 28/147 | 7,200 → 4,800 | 6,000 → 4,800 | 1,200 → 0 | 0 → 1,200 |

28/127 ค้างบิลตุลาคม600บาท; 28/147 ค้างกันยายนและตุลาคมรวม1,200บาท เงินรับรวมสองบ้าน10,200บาทคงเดิม ยอดชำระรวมเพิ่ม1,200บาทเพราะเงินที่เคยเหลือผิดบ้านถูกนำไปชำระบิลบ้านที่ถูกต้อง ไม่ใช่รับเงินเพิ่ม

PayIn379 ของ28/127 วันที่1พ.ย.ยังคงPENDINGทุกฟิลด์ ไม่ได้รับยืนยันหรือรวมในยอดข้างต้น ไม่สร้างบิลพฤศจิกายน

## ขอบเขตที่แก้จริง

| PayIn | เวลาโอนไทย (2026) | บัญชีรับเดิม28/147 → REVERSED | บัญชีรับใหม่28/127 |
|---|---|---:|---:|
| 393 | 31 มี.ค.20:41 | 364 | 365 |
| 392 | 1 มิ.ย.08:47 | 363 | 366 |
| 391 | 1 ส.ค.09:18 | 362 | 367 |
| 390 | 2 ต.ค.12:47 | 361 | 368 |

- PayInเดิมทั้ง4เป็นADMIN_CREATED เปลี่ยนเฉพาะhouse_id/admin_note/updated_at คงผู้สร้าง/ผู้รับยืนยัน/เวลา/ยอด/สลิปและStatement linksเดิม ไม่มีการอ้างว่าลูกบ้าน28/147ส่งผิด
- บัญชีรับเดิมคงhouse147และยอด/received_at เปลี่ยนเป็นREVERSEDพร้อมเหตุผล เก็บPayInและbank IDsเดิมในreason/journal แล้วปล่อยunique referencesให้บัญชีรับใหม่ ไม่มีการลบแถว; reversed_by=NULL เพราะทำผ่านexecutorตามownerอนุมัติ ไม่สวมตัวเป็นuser2
- FIFOตามreceived_at/id → due_date/id ทั้งสองบ้าน เก็บคู่ชำระที่ถูกเดิม10คู่ เปลี่ยนpayments263/297/805/942/943เป็นREVERSED เพิ่ม944–950 รวม7คู่ และปรับstatus/notes/updated_atเฉพาะบิลที่ได้รับผล9ใบ
- PayIn24/141/269/346และบัญชีรับที่ถูกของ28/147คงเดิม ทั้งตารางbank_transactionsรวม456แถวไม่เปลี่ยน ยอด/เวลา/raw Statementไม่เปลี่ยน ไม่มีR2write
- ตรวจทุกcolumn/rowที่เปลี่ยน: จำกัด4ตารางที่ระบุ อีก22ตารางตรงเดิม บ้านอื่น155บ้านไม่เปลี่ยน

## การทดสอบและหลักฐาน

- สำรองสดแบบREPEATABLE READ READ ONLY + pg_export_snapshot และpg_dumpจากsnapshotเดียวกัน ทดลองrestorePostgreSQL17แยก เทียบทั้ง26ตาราง/count/hashและAlembicrevisionก่อนเขียน
- ซ้อมrollbackหลังแก้sourceและหลังจัดสรร, staleข้อมูลเปลี่ยนหยุดก่อนแก้, duplicateหยุด, commitแล้วอ่านซ้ำ, เพดานยอด/คู่บ้าน/Statement provenanceผ่าน
- FIFOเทียบoracleอิสระด้วยSQL cumulative interval intersectionกับตัวจัดสรรแบบวนยอด ผลตรงกัน
- ก่อนapplyสำรองสดอีกรอบและfingerprintตรงbaselineที่ซ้อม สคริปต์ล็อกตารางด้วยNOWAITก่อนsnapshotตรวจข้อมูล ไม่รอหลังwriterที่กำลังทำงาน; ทุกการแก้และตรวจอยู่ในtransactionเดียว ไม่มีช่วงรับยอดซ้ำ
- หลังcommitอ่านproductionใหม่ เทียบ26ตารางกับprepared journalตรงครบ แล้วbackupหลังแก้restoreผ่านและเทียบผลcommitตรงอีกครั้ง
- actual read handlersบนสำเนาก่อนapplyและสำเนากู้คืนหลังapply: Admin/residentuser34และ100ผ่านสิทธิ์บ้านและเห็นPayIn/10บิลตรงกัน; 28/127มี9accepted, 28/147มี4accepted; cash report/ประวัติชำระ/สถานะcanonicalตรงยอด; SELECT-onlyไม่เปลี่ยนข้อมูล ไม่ได้อ้างว่าทดสอบผ่านbrowserหรือHTTPauthenticatedจริง
- production `/ready` ตอบ200/database ok หลังแก้ ไม่มีredeploy

Backupก่อนapply19:57:02ไทย SHA256 `ee9d6561c22c26cc228354af19e4e08db520cec806a9fb4ed62a61e8e2084d8f`; หลังแก้19:57:57ไทย SHA256 `d455b728d97cd7c35dcff12faaa580fd35629460ba1573dc136effac5467311b`

Private evidence: `C:\Users\sanch\moobaan-db-backups\20261101-house28147-to28127` มีdump/metadata/fingerprints, sourceก่อนหลังทุกแถว, tests.json, read-views-test/final.json, production-COMMITTED.json, executorและhash รวมภาพที่ownerส่ง5ไฟล์พร้อมhash ไม่เก็บรายละเอียดผู้โอน/credentialsในrepo

## ข้อจำกัดและการรับช่วง

- GitHubdeployment metadataยืนยันRailway/Vercelsuccessที่51ec3e1และhealthผ่าน; ไม่ได้อ่านenvปัจจุบันซ้ำ เพราะRailwayCLIถูกWindowsApplicationControlบล็อกและcachedauthไม่มีtoken ไม่หลบนโยบายหรือเปลี่ยนenv งานนี้แก้DBเท่านั้น ไม่มีrestart/deployที่เรียกseed; ค่าseed/resetfalseล่าสุดที่มีหลักฐานอยู่ในrelease12ต.ค.
- DBdumpไม่รวมbytesR2ทั้งหมด เก็บภาพที่ownerส่งจากtempแยกไว้ ไม่อ้างว่าเป็นbackupR2objectทั้ง4; keyในDBและรูปบนR2ไม่ถูกแก้
- ห้ามรันexecutorสำเร็จแล้วซ้ำ หรือrestorebackupเก่าทับธุรกรรมใหม่ หากต้องแก้เพิ่มต้องตรวจข้อมูลสดและวางแผนใหม่
- รายงานและcontextรอบนี้local-only ยังไม่commit/push; สถานะรออนุมัติในspecเดิมเป็นประวัติ ถูกแทนด้วยคำอนุมัติและผลในรายงานนี้
