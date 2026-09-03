"""Pydantic schemas for Wrike Connector (Wrike API v4)."""
from __future__ import annotations
from typing import Any, Optional, List, Dict
from pydantic import BaseModel, Field

class NoParams(BaseModel):
    pass

class ConnectWrikeParams(BaseModel):
    label: str = Field(default="", description="Friendly connection label, e.g. Acme Wrike.")
    permanent_token: str = Field(..., description="Wrike Permanent Access Token (Bearer).")
    host: str = Field(default="www.wrike.com", description="Wrike host (www.wrike.com or app-eu.wrike.com).")

class DisconnectWrikeParams(BaseModel):
    connection_id: str = Field(..., description="Connection ID to remove.")

class ListFoldersParams(BaseModel):
    connection_id: str = Field(default="", description="Optional connection ID.")
    project: Optional[bool] = Field(default=None, description="Only return folders that are projects.")

class GetFolderParams(BaseModel):
    folder_id: str = Field(..., description="Wrike folder or project ID.")
    connection_id: str = Field(default="", description="Optional connection ID.")

class CreateFolderParams(BaseModel):
    parent_folder_id: str = Field(..., description="Parent folder ID.")
    title: str = Field(..., description="Folder/Project title.")
    description: str = Field(default="", description="Folder description.")
    project: bool = Field(default=False, description="Whether to create as a project.")
    connection_id: str = Field(default="", description="Optional connection ID.")

class ListTasksParams(BaseModel):
    folder_id: Optional[str] = Field(default=None, description="Optional folder ID to filter tasks.")
    status: Optional[str] = Field(default="Active", description="Task status: Active, Completed, Deferred, Cancelled.")
    connection_id: str = Field(default="", description="Optional connection ID.")

class GetTaskParams(BaseModel):
    task_id: str = Field(..., description="Wrike task ID.")
    connection_id: str = Field(default="", description="Optional connection ID.")

class CreateTaskParams(BaseModel):
    folder_id: str = Field(..., description="Folder ID where the task will be created.")
    title: str = Field(..., description="Task title.")
    description: str = Field(default="", description="Task description.")
    status: str = Field(default="Active", description="Task status.")
    importance: str = Field(default="Normal", description="Task importance: High, Normal, Low.")
    connection_id: str = Field(default="", description="Optional connection ID.")

class UpdateTaskParams(BaseModel):
    task_id: str = Field(..., description="Task ID to update.")
    title: Optional[str] = Field(default=None, description="New title.")
    status: Optional[str] = Field(default=None, description="New status.")
    importance: Optional[str] = Field(default=None, description="New importance.")
    connection_id: str = Field(default="", description="Optional connection ID.")

class ListCommentsParams(BaseModel):
    task_id: Optional[str] = Field(default=None, description="Task ID to list comments for.")
    folder_id: Optional[str] = Field(default=None, description="Folder ID to list comments for.")
    connection_id: str = Field(default="", description="Optional connection ID.")

class AddCommentParams(BaseModel):
    text: str = Field(..., description="Comment text.")
    task_id: Optional[str] = Field(default=None, description="Task ID.")
    folder_id: Optional[str] = Field(default=None, description="Folder ID.")
    connection_id: str = Field(default="", description="Optional connection ID.")

class CreateTimelogParams(BaseModel):
    task_id: str = Field(..., description="Task ID to log time against.")
    hours: float = Field(..., description="Hours spent (e.g. 1.5).")
    tracked_date: Optional[str] = Field(default=None, description="Date in YYYY-MM-DD format.")
    comment: str = Field(default="", description="Optional timelog note.")
    connection_id: str = Field(default="", description="Optional connection ID.")

class AuditHealthParams(BaseModel):
    connection_id: str = Field(default="", description="Optional connection ID.")

# Return models
class WrikeConnection(BaseModel):
    id: str = Field(..., description="Connection ID")
    label: str = Field(..., description="Connection label")
    host: str = Field(default="www.wrike.com", description="Wrike Host")
    status: str = Field(default="connected", description="Connection status")

class ConnectionList(BaseModel):
    connections: List[WrikeConnection] = Field(default_factory=list)
    count: int = Field(default=0)

class ConnectResult(BaseModel):
    id: str = Field(..., description="Connection ID")
    label: str = Field(..., description="Connection label")
    status: str = Field(default="connected", description="Status")

class DisconnectResult(BaseModel):
    success: bool = Field(default=True)
    message: str = Field(...)

class GenericListResult(BaseModel):
    items: List[Dict[str, Any]] = Field(default_factory=list)
    count: int = Field(default=0)

class GenericRecordResult(BaseModel):
    data: Dict[str, Any] = Field(default_factory=dict)
    id: Optional[str] = Field(default=None)

class HealthAuditResult(BaseModel):
    status: str = Field(..., description="Audit status: healthy, degraded, or error")
    user: str = Field(default="Unknown", description="User or workspace name")
    folders_count: int = Field(default=0, description="Accessible folder count")
    summary: str = Field(..., description="Human-readable summary")
