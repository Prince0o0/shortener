.PHONY: install run clean

install:
	python3 -m venv .venv
	.venv/bin/pip install -q -r requirements.txt

run:
	.venv/bin/uvicorn app.main:app --reload

clean:
	rm -rf .venv links.db

test:
	@echo "ยังไม่มี test อัตโนมัติ จะเพิ่มในบทที่ 3"

lint:
	@echo "ยังไม่มี lint ในบทนี้"
