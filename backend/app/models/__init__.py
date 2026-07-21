# Import all models here so they register with Base.metadata.
# This is required for Alembic autogenerate to detect all tables.

from app.models.auth import RefreshToken
from app.models.checklist import (
    ChecklistInstance,
    ChecklistInstanceItem,
    ChecklistTemplate,
    ChecklistTemplateItem,
)
from app.models.integration import Integration
from app.models.task import Label, Task, TaskLabel
from app.models.user import OAuthAccount, User
from app.models.work_item import WorkItem

__all__ = [
    "User",
    "OAuthAccount",
    "Integration",
    "WorkItem",
    "Task",
    "Label",
    "TaskLabel",
    "ChecklistTemplate",
    "ChecklistTemplateItem",
    "ChecklistInstance",
    "ChecklistInstanceItem",
    "RefreshToken",
]
