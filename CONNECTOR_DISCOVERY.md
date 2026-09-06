# Wrike Connector — Discovery & Feature Matrix

## 1. Classification of Capabilities

| Capability | Inbound (Imperal -> Wrike) | Outbound (Wrike -> Imperal) | Coverage |
| :--- | :---: | :---: | :---: |
| Folders & Projects | Write (Create Folder) | Read (List, Get) | Both |
| Tasks | Write (Create, Update) | Read (List, Get) | Both |
| Comments | Write (Add Comment) | Read (List) | Both |
| Timelogs | Write (Create Timelog) | Read | Both |
| Health Audit | Analytical (Inspect Folders/Tasks) | - | Internal |

---

## 2. Feature Tiers

### Tier 1 — Core Essentials
- `connect_wrike`: Подключение по Permanent Access Token.
- `list_folders`: Просмотр дерева папок и проектов.
- `get_folder`: Детали конкретной папки/проекта.
- `create_folder`: Создание новой папки/проекта.
- `list_tasks`: Получение списка задач.
- `get_task`: Чтение задачи по ID.
- `create_task`: Создание задачи в указанной папке.
- `update_task`: Обновление названия, описания или статуса задачи.

### Tier 2 — Extended Collaboration
- `list_comments`: Просмотр комментариев к задаче или папке.
- `add_comment`: Добавление комментария.
- `create_timelog`: Списание отработанных часов на задачу.
- `audit_wrike_health`: Value-add аудит здоровья и активности.
