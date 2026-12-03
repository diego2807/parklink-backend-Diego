"""prueba rollback falla a proposito

Revision ID: 894bea43a6e6
Revises: c3d8e5f7a9b1
Create Date: 2026-12-03 10:48:47.217030

"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "894bea43a6e6"
down_revision = "c3d8e5f7a9b1"
branch_labels = None
depends_on = None


def upgrade():
    op.execute("SELECT * FROM tabla_que_no_existe")


def downgrade():
    pass
