"""seed initial sources

Revision ID: 974fb72d3f59
Revises: 2c6bd9166cf0
Create Date: 2026-12-16 21:50:21.383948

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '974fb72d3f59'
down_revision: Union[str, Sequence[str], None] = '2c6bd9166cf0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

# A lightweight description of the `sources` table as it exists at THIS point
# in the migration history. We deliberately don't import app.db.models.Source:
# models change over time, but this migration must keep working forever.
sources_table = sa.table(
    "sources",
    sa.column("name", sa.String),
    sa.column("feed_url", sa.Text),
    sa.column("homepage_url", sa.Text),
)

# Defined once, used by both upgrade() and downgrade().
# Every feed URL was checked to return valid RSS (2026-12-16).
# Mix: 3 good-news sites (classifier should approve most) +
#      7 general/science sources (classifier has to actually filter).
SEED_SOURCES = [
    {
        "name": "Good News Network",
        "feed_url": "https://www.goodnewsnetwork.org/feed/",
        "homepage_url": "https://www.goodnewsnetwork.org",
    },
    {
        "name": "Reasons to be Cheerful",
        "feed_url": "https://reasonstobecheerful.world/feed/",
        "homepage_url": "https://reasonstobecheerful.world",
    },
    {
        "name": "The Optimist Daily",
        "feed_url": "https://www.optimistdaily.com/feed/",
        "homepage_url": "https://www.optimistdaily.com",
    },
    {
        "name": "BBC News – Science & Environment",
        "feed_url": "https://feeds.bbci.co.uk/news/science_and_environment/rss.xml",
        "homepage_url": "https://www.bbc.co.uk/news/science_and_environment",
    },
    {
        "name": "BBC News – Health",
        "feed_url": "https://feeds.bbci.co.uk/news/health/rss.xml",
        "homepage_url": "https://www.bbc.co.uk/news/health",
    },
    {
        "name": "NPR News",
        "feed_url": "https://feeds.npr.org/1001/rss.xml",
        "homepage_url": "https://www.npr.org",
    },
    {
        "name": "ScienceDaily",
        "feed_url": "https://www.sciencedaily.com/rss/top.xml",
        "homepage_url": "https://www.sciencedaily.com",
    },
    {
        "name": "NASA News Releases",
        "feed_url": "https://www.nasa.gov/news-release/feed/",
        "homepage_url": "https://www.nasa.gov",
    },
    {
        "name": "Mongabay",
        "feed_url": "https://news.mongabay.com/feed/",
        "homepage_url": "https://news.mongabay.com",
    },
    {
        "name": "Smithsonian Magazine",
        "feed_url": "https://www.smithsonianmag.com/rss/latest_articles/",
        "homepage_url": "https://www.smithsonianmag.com",
    },
]
def upgrade() -> None:
    """Insert the starter news feeds.

    Only name/feed_url/homepage_url are given; Postgres fills in id, enabled,
    fetch_interval_minutes and created_at from the server defaults.
    """
    op.bulk_insert(sources_table, SEED_SOURCES)


def downgrade() -> None:
    """Remove ONLY the rows this migration added, not anything added later."""
    seeded_urls = [s["feed_url"] for s in SEED_SOURCES]
    op.execute(
        sources_table.delete().where(sources_table.c.feed_url.in_(seeded_urls))
    )