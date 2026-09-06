# Wrike Connector — Ideal Onboarding Flow

1. Пользователь открывает Wrike Connector в Imperal Cloud.
2. Вводит Permanent Access Token из раздела Apps & Integrations Wrike.
3. Система валидирует токен через вызов `GET /api/v4/account`.
4. Сохранение учетных данных и переход к списку папок и задач.
