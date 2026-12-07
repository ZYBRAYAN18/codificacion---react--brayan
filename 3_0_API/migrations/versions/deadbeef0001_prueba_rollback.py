"""prueba rollback temporal

Revision ID: deadbeef0001
Revises: b657d4a94df8
Create Date: 2026-12-07 13:45:00.000000

"""

from alembic import op

# revision identifiers, used by Alembic.
revision = "deadbeef0001"
down_revision = "b657d4a94df8"
branch_labels = None
depends_on = None


def upgrade():
    op.execute("SELECT * FROM tabla_que_no_existe")


def downgrade():
    pass
