"""create users table

Revision ID: 89228853645b
Revises: 
Create Date: 2026-01-14 18:00:10.852258

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '89228853645b'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'users',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('uuid', sa.String(36), unique=True),
        sa.Column('username', sa.String(50), unique=True),
        sa.Column('email', sa.String(191), unique=True),
        sa.Column('phone', sa.String(191), unique=True),
        sa.Column('password', sa.String(191)),
        sa.Column('is_active', sa.Boolean, default=0,comment = "0 = False, 1 = True"),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), onupdate=sa.func.now(), nullable=True),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True),
    )
    


def downgrade() -> None:
    op.drop_table('users')
