"""add  published column to posts table

Revision ID: 2ecd7cff70d4
Revises: 0933787aa9b5
Create Date: 2026-12-15 22:23:23.321738

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2ecd7cff70d4'
down_revision: Union[str, Sequence[str], None] = '0933787aa9b5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "posts",
        sa.Column("published", sa.Boolean(), nullable=False, server_default="TRUE"),
        schema="fastapi",
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts", "published", schema="fastapi")
