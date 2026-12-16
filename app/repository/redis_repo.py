"""repository ที่เก็บข้อมูลใน Redis: ลิงก์หนึ่งอันเป็น hash ที่ key link:<รหัส>"""

import redis

from app.repository.base import Link, LinkRepository

KEY_PREFIX = "link:"


class RedisLinkRepository(LinkRepository):
    def __init__(self, client: redis.Redis):
        self.r = client

    def _key(self, code: str) -> str:
        return KEY_PREFIX + code

    def add(self, link: Link) -> None:
        key = self._key(link.code)
        # hsetnx เขียนเฉพาะเมื่อยังไม่มี จึงกันรหัสซ้ำได้
        if not self.r.hsetnx(key, "url", link.url):
            raise ValueError(f"รหัส {link.code} มีอยู่แล้ว")
        self.r.hset(key, mapping={"clicks": link.clicks, "created_at": link.created_at})

    def get(self, code: str) -> Link | None:
        data = self.r.hgetall(self._key(code))
        if not data:
            return None
        return Link(code, data["url"], int(data["clicks"]), data["created_at"])

    def increment_clicks(self, code: str) -> None:
        key = self._key(code)
        if self.r.exists(key):
            self.r.hincrby(key, "clicks", 1)

    def ping(self) -> None:
        self.r.ping()
