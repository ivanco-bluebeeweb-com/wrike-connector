"""Resource operation handlers for Wrike Connector."""
from __future__ import annotations
from typing import Any
from imperal_sdk import ActionResult
from app import chat
from handlers_connection import resolve_client
from schemas import (
    ListFoldersParams, GetFolderParams, CreateFolderParams,
    ListTasksParams, GetTaskParams, CreateTaskParams, UpdateTaskParams,
    ListCommentsParams, AddCommentParams, CreateTimelogParams,
    GenericListResult, GenericRecordResult
)

@chat.function(
    "list_folders",
    "List folders and projects in Wrike.",
    action_type="read",
    chain_callable=True,
    data_model=GenericListResult
)
async def list_folders(ctx, params: ListFoldersParams) -> ActionResult:
    """List folders and projects in Wrike."""
    client = await resolve_client(ctx, params.connection_id)
    try:
        folders = await client.list_folders(project=params.project)
        return ActionResult.success(GenericListResult(items=folders, count=len(folders)), summary=f"Found {len(folders)} folder(s).")
    except Exception as e:
        return ActionResult.error(f"Error listing folders: {e}")

@chat.function(
    "get_folder",
    "Get details of a Wrike folder or project.",
    action_type="read",
    chain_callable=True,
    data_model=GenericRecordResult
)
async def get_folder(ctx, params: GetFolderParams) -> ActionResult:
    """Get a single Wrike folder or project by ID."""
    client = await resolve_client(ctx, params.connection_id)
    try:
        folder = await client.get_folder(folder_id=params.folder_id)
        return ActionResult.success(GenericRecordResult(data=folder, id=params.folder_id), summary=f"Loaded folder {params.folder_id}.")
    except Exception as e:
        return ActionResult.error(f"Error getting folder: {e}")

@chat.function(
    "create_folder",
    "Create a new folder or project in Wrike.",
    action_type="write",
    chain_callable=True,
    event="wrike-connector.create_folder",
    effects=["create:folder"],
    data_model=GenericRecordResult
)
async def create_folder(ctx, params: CreateFolderParams) -> ActionResult:
    """Create a new folder or project in Wrike."""
    client = await resolve_client(ctx, params.connection_id)
    try:
        folder = await client.create_folder(
            parent_folder_id=params.parent_folder_id,
            title=params.title,
            description=params.description,
            project=params.project
        )
        return ActionResult.success(GenericRecordResult(data=folder, id=folder.get("id")), summary=f"Created folder '{params.title}'.")
    except Exception as e:
        return ActionResult.error(f"Error creating folder: {e}")

@chat.function(
    "list_tasks",
    "List tasks in Wrike.",
    action_type="read",
    chain_callable=True,
    data_model=GenericListResult
)
async def list_tasks(ctx, params: ListTasksParams) -> ActionResult:
    """List tasks in Wrike with optional folder and status filters."""
    client = await resolve_client(ctx, params.connection_id)
    try:
        tasks = await client.list_tasks(folder_id=params.folder_id, status=params.status)
        return ActionResult.success(GenericListResult(items=tasks, count=len(tasks)), summary=f"Found {len(tasks)} task(s).")
    except Exception as e:
        return ActionResult.error(f"Error listing tasks: {e}")

@chat.function(
    "get_task",
    "Get details of a Wrike task by task ID.",
    action_type="read",
    chain_callable=True,
    data_model=GenericRecordResult
)
async def get_task(ctx, params: GetTaskParams) -> ActionResult:
    """Get detailed task information by task ID."""
    client = await resolve_client(ctx, params.connection_id)
    try:
        task = await client.get_task(task_id=params.task_id)
        return ActionResult.success(GenericRecordResult(data=task, id=params.task_id), summary=f"Loaded task {params.task_id}.")
    except Exception as e:
        return ActionResult.error(f"Error getting task: {e}")

@chat.function(
    "create_task",
    "Create a new task in a Wrike folder.",
    action_type="write",
    chain_callable=True,
    event="wrike-connector.create_task",
    effects=["create:task"],
    data_model=GenericRecordResult
)
async def create_task(ctx, params: CreateTaskParams) -> ActionResult:
    """Create a new task in a Wrike folder."""
    client = await resolve_client(ctx, params.connection_id)
    try:
        task = await client.create_task(
            folder_id=params.folder_id,
            title=params.title,
            description=params.description,
            status=params.status,
            importance=params.importance
        )
        return ActionResult.success(GenericRecordResult(data=task, id=task.get("id")), summary=f"Created task '{params.title}'.")
    except Exception as e:
        return ActionResult.error(f"Error creating task: {e}")

@chat.function(
    "update_task",
    "Update selected fields of an existing task.",
    action_type="write",
    chain_callable=True,
    event="wrike-connector.update_task",
    effects=["update:task"],
    data_model=GenericRecordResult
)
async def update_task(ctx, params: UpdateTaskParams) -> ActionResult:
    """Update task properties such as title, status, or dates."""
    client = await resolve_client(ctx, params.connection_id)
    try:
        task = await client.update_task(
            task_id=params.task_id,
            title=params.title,
            status=params.status,
            importance=params.importance
        )
        return ActionResult.success(GenericRecordResult(data=task, id=params.task_id), summary=f"Updated task {params.task_id}.")
    except Exception as e:
        return ActionResult.error(f"Error updating task: {e}")

@chat.function(
    "list_comments",
    "List comments on a Wrike task or folder.",
    action_type="read",
    chain_callable=True,
    data_model=GenericListResult
)
async def list_comments(ctx, params: ListCommentsParams) -> ActionResult:
    """List comments on a Wrike task."""
    client = await resolve_client(ctx, params.connection_id)
    try:
        comments = await client.list_comments(task_id=params.task_id, folder_id=params.folder_id)
        return ActionResult.success(GenericListResult(items=comments, count=len(comments)), summary=f"Found {len(comments)} comment(s).")
    except Exception as e:
        return ActionResult.error(f"Error listing comments: {e}")

@chat.function(
    "add_comment",
    "Add a comment to a Wrike task or folder.",
    action_type="write",
    chain_callable=True,
    event="wrike-connector.add_comment",
    effects=["create:comment"],
    data_model=GenericRecordResult
)
async def add_comment(ctx, params: AddCommentParams) -> ActionResult:
    """Add a plain-text comment to a Wrike task."""
    client = await resolve_client(ctx, params.connection_id)
    try:
        comment = await client.add_comment(text=params.text, task_id=params.task_id, folder_id=params.folder_id)
        return ActionResult.success(GenericRecordResult(data=comment, id=comment.get("id")), summary="Added comment.")
    except Exception as e:
        return ActionResult.error(f"Error adding comment: {e}")

@chat.function(
    "create_timelog",
    "Create a timelog entry for a Wrike task.",
    action_type="write",
    chain_callable=True,
    event="wrike-connector.create_timelog",
    effects=["create:timelog"],
    data_model=GenericRecordResult
)
async def create_timelog(ctx, params: CreateTimelogParams) -> ActionResult:
    """Track time spent on a task with tracked hours and date."""
    client = await resolve_client(ctx, params.connection_id)
    try:
        timelog = await client.create_timelog(
            task_id=params.task_id,
            hours=params.hours,
            tracked_date=params.tracked_date,
            comment=params.comment
        )
        return ActionResult.success(GenericRecordResult(data=timelog, id=timelog.get("id")), summary=f"Logged {params.hours} hour(s).")
    except Exception as e:
        return ActionResult.error(f"Error logging time: {e}")
