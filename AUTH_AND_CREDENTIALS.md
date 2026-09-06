# Wrike Connector — Authentication & Credentials Standard

## 1. Supported Authentication Mechanisms
1. **Permanent Access Token / Personal API Token**:
   - Формируется в Wrike: Настройки профиля -> Apps & Integrations -> API -> Permanent Access Tokens.
   - Передается в заголовке `Authorization: Bearer <token>`.
2. **OAuth 2.0 Web Flow**:
   - Авторизация: `https://login.wrike.com/oauth2/authorize/v4`
   - Обмен токена: `https://login.wrike.com/oauth2/token/v4`
   - Scope: `amReadOnlyDefault, amReadWriteDefault`.
3. **Machine-to-Machine / Client Credentials**:
   - Для бессерверных и фоновых интеграций.

## 2. Storage & Security
- Секреты хранятся исключительно в зашифрованном хранилище `ctx.secrets`.
- Токены маскируются в ответах API и панелях.
