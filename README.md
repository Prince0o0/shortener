# Shortener

แอปลิงก์สั้น จัดโครงตามหลัก 12-factor (บทที่ 2)

## โครงสร้าง

- `app/api/` — HTTP endpoint (FastAPI)
- `app/service/` — กฎทางธุรกิจ (ไม่รู้จัก HTTP, ไม่เขียน SQL)
- `app/repository/` — เข้าถึงฐานข้อมูล (SQLite)
- `app/config.py` — อ่านค่าตั้งค่าจาก environment variable

## วิธีติดตั้งและรัน

```bash
cp .env.example .env   # แก้ค่าตามเครื่องตัวเองถ้าจำเป็น
make install
make run
```

## Environment variables

| ตัวแปร | ความหมาย | ตัวอย่าง |
|---|---|---|
| `BASE_URL` | URL ฐานที่ใช้สร้าง short URL | `http://localhost:8000` |
| `DATABASE_PATH` | ไฟล์ฐานข้อมูล SQLite | `links.db` |
| `LOG_LEVEL` | ระดับ log (`DEBUG`/`INFO`/`WARNING`/`ERROR`) | `INFO` |

## ตรวจสถานะ

`GET /healthz` — คืน `200` ถ้าฐานข้อมูลใช้งานได้, คืน `503` ถ้าใช้ไม่ได้
