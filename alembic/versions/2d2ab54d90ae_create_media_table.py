"""create media table

Revision ID: 2d2ab54d90ae
Revises: 89228853645b
Create Date: 2026-01-14 18:50:18.261974

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2d2ab54d90ae'
down_revision: Union[str, Sequence[str], None] = '89228853645b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'media',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('model_type', sa.String(100)),
        sa.Column('model_id', sa.Integer),
        sa.Column('type', sa.String(50)),
        sa.Column('name', sa.String(191)),
        sa.Column('role', sa.String(50)),
        sa.Column('path', sa.String(255)),
        sa.Column('file_size', sa.String(50)),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), onupdate=sa.func.now(), nullable=True),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True),
    )


def downgrade() -> None:
    op.drop_table('media')
