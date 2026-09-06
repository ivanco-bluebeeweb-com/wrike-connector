# Wrike Connector — Preparation & Architecture

**Service**: Wrike (Citrix / Vista Equity Partners)  
**Target API**: Wrike REST API v4  
**Endpoint**: `https://www.wrike.com/api/v4`  
**Auth Endpoint**: `https://login.wrike.com/oauth2/authorize/v4` & `https://login.wrike.com/oauth2/token/v4`  
**Official Docs**: `https://developers.wrike.com/api/v4/overview/`

---

## 1. Executive Summary & Market Position
Wrike — enterprise-платформа управления проектами и ресурсами (~8% рынка CWM).
Коннектор Imperal Cloud предоставляет:
- Подключение по Permanent Access Token (Bearer) и OAuth 2.0;
- Навигацию по структуре папок и проектов (Folders / Projects);
- Полный CRUD задач (Tasks);
- Учет комментариев к задачам и папкам;
- Списание трудозатрат (Timelog);
- Value-add аудит здоровья структуры проектов и задач.

---

## 2. Ключевые архитектурные особенности API
1. **Folders vs Projects**: В API v4 проекты являются расширением папок (объект `folder` с дополнительными полями `project`).
2. **Параметры и создание**: Задачи создаются внутри папок через `POST /folders/{folderId}/tasks`.
3. **Timelog**: Записи трудозатрат создаются через `POST /tasks/{taskId}/timelogs`.
4. **Rate Limits**: До 100 запросов в минуту.
