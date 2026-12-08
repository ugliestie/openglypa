"""добавление drown и nuke

Revision ID: cff37d647ca8
Revises: 7340ca170852
Create Date: 2026-12-07 23:08:15.500765

"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "cff37d647ca8"
down_revision: str | Sequence[str] | None = "7340ca170852"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    with op.batch_alter_table("group_commands_settings", schema=None) as batch_op:
        batch_op.add_column(
            sa.Column(
                "drown", sa.Boolean(), nullable=True, default=1, server_default="1"
            )
        )
        batch_op.add_column(
            sa.Column(
                "nuke", sa.Boolean(), nullable=True, default=1, server_default="1"
            )
        )


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table("group_commands_settings", schema=None) as batch_op:
        batch_op.drop_column("nuke")
        batch_op.drop_column("drown")
