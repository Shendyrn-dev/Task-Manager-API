
"""set task field constraints and defaults

Revision ID: d989dfa23fdf
Revises: 97fa2ff6f8f1
Create Date: 2026-12-14 14:22:51.918205

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd989dfa23fdf'
down_revision: Union[str, Sequence[str], None] = '97fa2ff6f8f1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    # Set title maximum length to 100 characters
    op.alter_column(
        'tasks',
        'title',
        existing_type=sa.String(),
        type_=sa.String(length=100),
        existing_nullable=False
    )

    # Set description maximum length to 500 characters
    op.alter_column(
        'tasks',
        'description',
        existing_type=sa.String(),
        type_=sa.String(length=500),
        existing_nullable=True
    )

    # Set database default for completed to false
    op.alter_column(
        'tasks',
        'completed',
        existing_type=sa.Boolean(),
        server_default=sa.text('false'),
        existing_nullable=False
    )


def downgrade() -> None:
    """Downgrade schema."""

    # Remove database default from completed
    op.alter_column(
        'tasks',
        'completed',
        existing_type=sa.Boolean(),
        server_default=None,
        existing_nullable=False
    )

    # Restore description to unlimited VARCHAR
    op.alter_column(
        'tasks',
        'description',
        existing_type=sa.String(length=500),
        type_=sa.String(),
        existing_nullable=True
    )

    # Restore title to unlimited VARCHAR
    op.alter_column(
        'tasks',
        'title',
        existing_type=sa.String(length=100),
        type_=sa.String(),
        existing_nullable=False
    )
