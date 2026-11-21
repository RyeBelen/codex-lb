"""Merge the upstream and fork migration histories."""

revision = "20261121_000000_merge_upstream_and_fork_heads"
down_revision = (
    "20260918_000000_merge_scim_and_overflow_heads",
    "20261005_010000_add_source_catalog_discovery",
)
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
