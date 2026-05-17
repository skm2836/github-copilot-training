from enum import Enum
from pydantic import BaseModel
from typing import Optional


class TaskStatus(str, Enum):
    """Available statuses for any task."""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETE = "complete"


class DeveloperTask(BaseModel):
    """Model for a single task logged by a developer."""
    task_id: int
    title: str
    status: TaskStatus = TaskStatus.PENDING
    hours_spent: float = 0.0


class DeveloperTaskCreate(BaseModel):
    """Input model for creating a new DeveloperTask (client should not supply task_id)."""
    title: str
    status: TaskStatus = TaskStatus.PENDING
    hours_spent: float = 0.0


class ProductivityReport(BaseModel):
    """The final calculated report."""
    total_tasks: int
    completed_tasks: int
    total_hours_spent: float
    completion_rate: float
class TaskCompletionMetrics(BaseModel):
    """Metrics related to task completion."""
    total_tasks: int
    completed_tasks: int
    pending_tasks: int
class TimeTrackingMetrics(BaseModel):
    """Metrics related to time tracking."""
    total_hours_spent: float
    average_hours_per_task: float

class DeveloperProductivityReport(BaseModel):
    """Comprehensive report on developer productivity."""
    task_completion: TaskCompletionMetrics
    time_tracking: TimeTrackingMetrics


class TaskStatusResponse(BaseModel):
    """Response model for single task status queries."""
    task_id: int
    status: TaskStatus

