"""Старые записи — в новые категории: донер и самса в «Фастфуд», чипсы и шоколад в «Сладости»

Приложение берёт привычки из истории: пока «самса» лежит в «Кафе», новая самса тоже
попадает туда. Поэтому один раз переносим старые записи туда, где им теперь место.
Регистр сравниваем в Python: lower() в SQLite не понимает кириллицу.

Revision ID: 0005
Revises: 0004
Create Date: 2026-11-30
"""

import sqlalchemy as sa
from alembic import op

revision = "0005"
down_revision = "0004"
branch_labels = None
depends_on = None

MOVES = [
    ("cafe", "fastfood", ("самс", "шаурм", "донер", "пицц", "бургер", "хот-дог", "хотдог",
                          "беляш", "чебурек", "kfc", "кфс", "макдон", "наггетс")),
    ("convenience", "sweets", ("чипс", "сухарик", "шоколад", "конфет", "жвачк", "газировк", "энергетик")),
    ("nuts", "sweets", ("чипс", "сухарик", "шоколад", "конфет", "снек")),
]


def upgrade() -> None:
    conn = op.get_bind()
    for old, new, words in MOVES:
        rows = conn.execute(
            sa.text("SELECT id, description FROM transactions WHERE category = :c"), {"c": old}
        ).all()
        ids = [r.id for r in rows if any(w in (r.description or "").lower() for w in words)]
        for rid in ids:
            conn.execute(sa.text("UPDATE transactions SET category = :n WHERE id = :i"), {"n": new, "i": rid})


def downgrade() -> None:
    # Какие записи были перенесены, уже не отличить — оставляем как есть
    pass
