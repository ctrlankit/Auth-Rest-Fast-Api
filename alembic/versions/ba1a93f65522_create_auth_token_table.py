"""create auth_token table

Revision ID: ba1a93f65522
Revises: 2d2ab54d90ae
Create Date: 2026-01-15 17:41:31.690762

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ba1a93f65522'
down_revision: Union[str, Sequence[str], None] = '2d2ab54d90ae'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'auth_access_token',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('client_id', sa.Integer),
        sa.Column('access_token', sa.String(191),nullable=False),
        sa.Column('is_revoked', sa.Boolean),
        sa.Column('expires_at', sa.DateTime(timezone=True)),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )


def downgrade() -> None:
    op.drop_table('auth_access_token')
