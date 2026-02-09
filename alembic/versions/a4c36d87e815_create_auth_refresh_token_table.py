"""create auth_refresh_token table

Revision ID: a4c36d87e815
Revises: ba1a93f65522
Create Date: 2026-01-15 17:49:23.175977

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "a4c36d87e815"
down_revision: Union[str, Sequence[str], None] = "ba1a93f65522"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "auth_refresh_token",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("client_id", sa.Integer),
        sa.Column("refresh_token", sa.String(191), nullable=False),
        sa.Column("is_revoked", sa.Boolean),
        sa.Column("expires_at", sa.DateTime(timezone=True)),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
    )


def downgrade() -> None:
    op.drop_table("auth_refresh_token")
