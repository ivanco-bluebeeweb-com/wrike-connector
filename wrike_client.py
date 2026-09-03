"""Wrike API v4 client implementation."""
from __future__ import annotations
import httpx
from typing import Any, Dict, List, Optional

class WrikeClient:
    def __init__(self, permanent_token: str, host: str = "www.wrike.com"):
        self.base_url = f"https://{host}/api/v4"
        self.headers = {
            "Authorization": f"Bearer {permanent_token}",
            "Content-Type": "application/json"
        }

    async def get_user(self) -> Dict[str, Any]:
        async with httpx.AsyncClient() as client:
            res = await client.get(f"{self.base_url}/contacts?me=true", headers=self.headers, timeout=15.0)
            res.raise_for_status()
            data = res.json().get("data", [])
            return data[0] if data else {}

    async def list_folders(self, project: Optional[bool] = None) -> List[Dict[str, Any]]:
        params = {}
        if project is not None:
            params["project"] = "true" if project else "false"
        async with httpx.AsyncClient() as client:
            res = await client.get(f"{self.base_url}/folders", headers=self.headers, params=params, timeout=15.0)
            res.raise_for_status()
            return res.json().get("data", [])

    async def get_folder(self, folder_id: str) -> Dict[str, Any]:
        async with httpx.AsyncClient() as client:
            res = await client.get(f"{self.base_url}/folders/{folder_id}", headers=self.headers, timeout=15.0)
            res.raise_for_status()
            data = res.json().get("data", [])
            return data[0] if data else {}

    async def create_folder(self, parent_folder_id: str, title: str, description: str = "", project: bool = False) -> Dict[str, Any]:
        payload: Dict[str, Any] = {"title": title}
        if description:
            payload["description"] = description
        if project:
            payload["project"] = {}
        async with httpx.AsyncClient() as client:
            res = await client.post(f"{self.base_url}/folders/{parent_folder_id}/folders", headers=self.headers, json=payload, timeout=15.0)
            res.raise_for_status()
            data = res.json().get("data", [])
            return data[0] if data else {}

    async def list_tasks(self, folder_id: Optional[str] = None, status: Optional[str] = "Active") -> List[Dict[str, Any]]:
        endpoint = f"{self.base_url}/folders/{folder_id}/tasks" if folder_id else f"{self.base_url}/tasks"
        params = {}
        if status:
            params["status"] = status
        async with httpx.AsyncClient() as client:
            res = await client.get(endpoint, headers=self.headers, params=params, timeout=15.0)
            res.raise_for_status()
            return res.json().get("data", [])

    async def get_task(self, task_id: str) -> Dict[str, Any]:
        async with httpx.AsyncClient() as client:
            res = await client.get(f"{self.base_url}/tasks/{task_id}", headers=self.headers, timeout=15.0)
            res.raise_for_status()
            data = res.json().get("data", [])
            return data[0] if data else {}

    async def create_task(self, folder_id: str, title: str, description: str = "", status: str = "Active", importance: str = "Normal") -> Dict[str, Any]:
        payload = {
            "title": title,
            "description": description,
            "status": status,
            "importance": importance
        }
        async with httpx.AsyncClient() as client:
            res = await client.post(f"{self.base_url}/folders/{folder_id}/tasks", headers=self.headers, json=payload, timeout=15.0)
            res.raise_for_status()
            data = res.json().get("data", [])
            return data[0] if data else {}

    async def update_task(self, task_id: str, title: Optional[str] = None, status: Optional[str] = None, importance: Optional[str] = None) -> Dict[str, Any]:
        payload = {}
        if title is not None:
            payload["title"] = title
        if status is not None:
            payload["status"] = status
        if importance is not None:
            payload["importance"] = importance
        async with httpx.AsyncClient() as client:
            res = await client.put(f"{self.base_url}/tasks/{task_id}", headers=self.headers, json=payload, timeout=15.0)
            res.raise_for_status()
            data = res.json().get("data", [])
            return data[0] if data else {}

    async def list_comments(self, task_id: Optional[str] = None, folder_id: Optional[str] = None) -> List[Dict[str, Any]]:
        if task_id:
            url = f"{self.base_url}/tasks/{task_id}/comments"
        elif folder_id:
            url = f"{self.base_url}/folders/{folder_id}/comments"
        else:
            url = f"{self.base_url}/comments"
        async with httpx.AsyncClient() as client:
            res = await client.get(url, headers=self.headers, timeout=15.0)
            res.raise_for_status()
            return res.json().get("data", [])

    async def add_comment(self, text: str, task_id: Optional[str] = None, folder_id: Optional[str] = None) -> Dict[str, Any]:
        if task_id:
            url = f"{self.base_url}/tasks/{task_id}/comments"
        elif folder_id:
            url = f"{self.base_url}/folders/{folder_id}/comments"
        else:
            raise ValueError("Either task_id or folder_id is required.")
        async with httpx.AsyncClient() as client:
            res = await client.post(url, headers=self.headers, json={"text": text}, timeout=15.0)
            res.raise_for_status()
            data = res.json().get("data", [])
            return data[0] if data else {}

    async def create_timelog(self, task_id: str, hours: float, tracked_date: Optional[str] = None, comment: str = "") -> Dict[str, Any]:
        payload: Dict[str, Any] = {"hours": hours}
        if tracked_date:
            payload["trackedDate"] = tracked_date
        if comment:
            payload["comment"] = comment
        async with httpx.AsyncClient() as client:
            res = await client.post(f"{self.base_url}/tasks/{task_id}/timelogs", headers=self.headers, json=payload, timeout=15.0)
            res.raise_for_status()
            data = res.json().get("data", [])
            return data[0] if data else {}
