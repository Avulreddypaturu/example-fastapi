"""create posts table

Revision ID: 0933787aa9b5
Revises: 
Create Date: 2026-12-15 22:02:33.984123

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0933787aa9b5'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("CREATE SCHEMA IF NOT EXISTS fastapi")
    op.create_table(
        "posts",
        sa.Column("id", sa.Integer(), nullable=False, primary_key=True),
        sa.Column("title", sa.String(), nullable=False),
        sa.Column("content", sa.String(), nullable=False),
        schema="fastapi",
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("posts", schema="fastapi")
