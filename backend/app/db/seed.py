"""
Idempotent seed runner for Oh My Work.

Run with:  make seed
Direct:    cd backend && python -m app.db.seed
"""

import asyncio
import logging

from sqlalchemy.dialects.postgresql import insert as pg_insert

from app.db.session import AsyncSessionLocal
from app.models.task import Label

logger = logging.getLogger(__name__)

_DEFAULT_LABELS: list[dict[str, str]] = [
    {"name": "Ad-hoc", "colour": "#6B7280"},
    {"name": "Learning", "colour": "#3B82F6"},
    {"name": "1:1 Follow-up", "colour": "#10B981"},
    {"name": "Project", "colour": "#8B5CF6"},
    {"name": "Priority", "colour": "#EF4444"},
]


async def seed_labels() -> None:
    async with AsyncSessionLocal() as session:
        stmt = pg_insert(Label).values(_DEFAULT_LABELS)
        stmt = stmt.on_conflict_do_nothing(constraint="uq_label_name")
        await session.execute(stmt)
        await session.commit()
    logger.info("Labels seeded (idempotent — existing labels unchanged).")


async def run() -> None:
    await seed_labels()
    logger.info("Seed complete.")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    asyncio.run(run())
