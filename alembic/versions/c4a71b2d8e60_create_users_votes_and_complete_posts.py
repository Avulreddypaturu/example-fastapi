"""create users and votes and complete posts

Revision ID: c4a71b2d8e60
Revises: 2ecd7cff70d4
Create Date: 2026-12-15

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "c4a71b2d8e60"
down_revision: Union[str, Sequence[str], None] = "2ecd7cff70d4"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("email", sa.String(), nullable=False),
        sa.Column("password", sa.String(), nullable=False),
        sa.Column(
            "created_at",
            sa.TIMESTAMP(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id", name="users_pkey"),
        sa.UniqueConstraint("email", name="users_email_key"),
        schema="fastapi",
    )
    op.create_index("ix_fastapi_users_id", "users", ["id"], schema="fastapi")

    op.add_column(
        "posts",
        sa.Column("owner_id", sa.Integer(), nullable=False),
        schema="fastapi",
    )
    op.add_column(
        "posts",
        sa.Column("rating", sa.Integer(), nullable=True),
        schema="fastapi",
    )
    op.add_column(
        "posts",
        sa.Column(
            "created_at",
            sa.TIMESTAMP(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        schema="fastapi",
    )
    op.create_foreign_key(
        "posts_owner_id_fkey",
        "posts",
        "users",
        ["owner_id"],
        ["id"],
        source_schema="fastapi",
        referent_schema="fastapi",
        ondelete="CASCADE",
    )
    op.create_index("ix_fastapi_posts_id", "posts", ["id"], schema="fastapi")

    op.create_table(
        "votes",
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("post_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(
            ["post_id"],
            ["fastapi.posts.id"],
            name="votes_post_id_fkey",
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["fastapi.users.id"],
            name="votes_user_id_fkey",
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("user_id", "post_id", name="votes_pkey"),
        schema="fastapi",
    )


def downgrade() -> None:
    op.drop_table("votes", schema="fastapi")
    op.drop_index("ix_fastapi_posts_id", table_name="posts", schema="fastapi")
    op.drop_constraint(
        "posts_owner_id_fkey",
        "posts",
        schema="fastapi",
        type_="foreignkey",
    )
    op.drop_column("posts", "created_at", schema="fastapi")
    op.drop_column("posts", "rating", schema="fastapi")
    op.drop_column("posts", "owner_id", schema="fastapi")
    op.drop_index("ix_fastapi_users_id", table_name="users", schema="fastapi")
    op.drop_table("users", schema="fastapi")