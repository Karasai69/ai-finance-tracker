"""Сэндвичи, бутерброды, пирожки и прочая еда на ходу — из «Кафе» в «Фастфуд»

Revision ID: 0006
Revises: 0005
Create Date: 2026-12-02
"""

import sqlalchemy as sa
from alembic import op

revision = "0006"
down_revision = "0005"
branch_labels = None
depends_on = None

WORDS = ("сендвич", "сэндвич", "сандвич", "бутерброд", "пирожк", "пирожок", "сосиск",
         "хачапури", "лаваш", "ролл", "кесадиль")


def upgrade() -> None:
    conn = op.get_bind()
    rows = conn.execute(sa.text("SELECT id, description FROM transactions WHERE category = 'cafe'")).all()
    for r in rows:
        if any(w in (r.description or "").lower() for w in WORDS):
            conn.execute(sa.text("UPDATE transactions SET category = 'fastfood' WHERE id = :i"), {"i": r.id})


def downgrade() -> None:
    pass
