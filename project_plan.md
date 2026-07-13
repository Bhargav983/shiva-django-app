# Project Plan

## 1. Project Overview

This Django project supports three main business areas:

1. Admin portal for managing agents.
2. APIs used by the mobile app for account creation, money collection, balance updates, and reporting.
3. Agent portal where agents log in, upload Excel/DAT account data, and download collection/report Excel files.

The current backend is a Django application with Django REST Framework endpoints, HTML templates, SQLite database support, static assets, and Excel processing through `openpyxl`.

## 2. Current Application Modules

### Django Project

- Project package: `product_api`
- Main app: `api`
- Database: SQLite in development through `db.sqlite3`
- REST framework: `djangorestframework`
- Realtime/chat support: Django Channels configured with in-memory channel layer
- Static serving: WhiteNoise

### Key Files

- `manage.py` - Django command entry point
- `product_api/settings.py` - Django settings
- `product_api/urls.py` - Root URL routing
- `api/models.py` - Main data models
- `api/views.py` - Web views and API views
- `api/urls.py` - App URL routing
- `api/serializers.py` - DRF serializers
- `api/templates/` - Admin, agent, upload, download, login, and dashboard pages

## 3. User Roles

### Admin

Admin users manage the operational setup of the system.

Responsibilities:

- Log in to the admin dashboard.
- Create, update, view, and delete agents.
- Update agent subscriptions and license dates.
- View agent details.
- Monitor uploaded account and collection data.

Main routes:

- `/adminlogin/`
- `/admindashboard/`
- `/agents/`
- `/agents/create/`
- `/agents/update/<agent_id>/`
- `/agents/delete/<agent_id>/`
- `/update-sub/<agent_id>/`
- `/agent-details/<agent_id>/`

### Agent

Agents use the web portal to work with customer/account data.

Responsibilities:

- Log in and log out.
- Upload Excel account data.
- Upload DAT data.
- Download Excel reports.
- Read uploaded data.
- Submit received collection amounts.

Main routes:

- `/login`
- `/logout`
- `/uploadExcel/`
- `/uploadDat/`
- `/downloadExcel.html` through report/download flows
- `/readData/`
- `/saverecieved/`
- `/savereport/`

### Mobile App User

The mobile app consumes API endpoints for customer/account and collection workflows.

Responsibilities:

- Fetch account lists.
- Add new accounts.
- Save money collection entries.
- Update account balances.
- Fetch latest accounts for an agent.
- Fetch saved/downloaded collection data.

Main routes:

- `/product-list/`
- `/product-detail/<id>/`
- `/accounts-list/<agent_name>`
- `/product-create/`
- `/product-update/<id>/`
- `/save-mobile/`
- `/saved-list/`
- `/saved-detail/<id>/<agentName>/`
- `/saved-detail-user/<account_no>/`
- `/add_new_account/`
- `/get_new_accounts/`
- `/latest-accounts/<agent_name>/`

## 4. Data Model Summary

### `Product`

Represents a customer/account record.

Important fields:

- `AccountNo`
- `AccountType`
- `Name`
- `PreviousBalance`
- `OpenDate`
- `Mobile`
- `AgentName`

### `downloadexcel`

Represents collection/download records, including balance movement and received money.

Important fields:

- Account/customer fields from `Product`
- `PresentBalance`
- `Today`
- `Time`
- `Recieved`

### `reporttoday`

Represents daily collection report entries.

Important fields:

- `AccountNo`
- `AccountType`
- `Name`
- `Recieved`
- `OpenDate`
- `Mobile`
- `AgentName`

### `agent`

Represents an agent account and subscription/license information.

Important fields:

- `first_name`
- `last_name`
- `username`
- `email`
- `mobile`
- `password`
- `bank`
- `agentPrinterCode`
- `subscription_date`
- `subscription_period`
- `license_end_date`

### `admindata`

Represents admin users. Passwords are hashed on save.

### `SubscriptionHistory`

Stores subscription/license changes for each agent.

### `chat`

Stores simple chat messages between users.

## 5. Core Workflows

### Admin Agent Management

1. Admin logs in.
2. Admin opens the agents dashboard.
3. Admin creates or updates agent details.
4. Admin sets subscription and license dates.
5. Admin reviews agent detail pages.
6. Admin deletes inactive agents when required.

### Agent Excel Upload

1. Agent logs in.
2. Agent uploads Excel account data.
3. System reads rows from the uploaded file.
4. System creates or updates account records.
5. Agent can view uploaded data.
6. Agent can download reports or collection Excel files.

### Mobile Money Collection

1. Mobile app fetches accounts assigned to an agent.
2. Agent/customer selects an account.
3. Mobile app submits received amount.
4. Backend stores the collection record.
5. Backend updates or exposes the latest balance.
6. Mobile app can fetch saved collection data and latest accounts.

### New Account Creation

1. Mobile app sends new account details.
2. Backend validates account data.
3. Backend creates a `Product` account.
4. Backend exposes new accounts through latest/new account APIs.

## 6. API Plan

### Account APIs

- List all accounts.
- List accounts by agent.
- View account detail.
- Create account.
- Update account.
- Delete account.
- Add new account from mobile app.
- Fetch latest accounts for an agent.

### Collection APIs

- Save collection from mobile app.
- Save collection from web form.
- View saved collection list.
- View saved collection detail by account or agent.
- Delete collection/download record.

### Report APIs

- Insert daily report entry.
- List daily reports.
- Delete report entry.
- Export report to Excel.

### Agent/Admin APIs

- Create agent.
- Update agent.
- Delete agent.
- Update subscription.
- View agent details.

## 7. Technical Improvement Plan

### Phase 1: Stabilize Current System

- Confirm all existing routes work.
- Document all endpoints and expected request/response formats.
- Add basic smoke tests for login, account list, account creation, collection save, and Excel upload.
- Review current templates for broken links or duplicate flows.
- Fix model naming consistency where possible without breaking existing database tables.

### Phase 2: Data and Money Safety

- Add validation for account numbers, received amounts, balances, mobile numbers, and dates.
- Prevent duplicate account numbers for the same agent unless the business requires duplicates.
- Ensure money updates are atomic so partial failures do not corrupt balances.
- Add audit records for collection changes.
- Add clear error messages for failed mobile API requests.

### Phase 3: Authentication and Security

- Move secrets out of `settings.py` into environment variables.
- Replace plain-text agent passwords with hashed passwords.
- Add proper authentication for mobile APIs.
- Restrict admin-only routes to admin users.
- Restrict agent routes to logged-in agents.
- Review CORS settings before production deployment.
- Turn off wildcard hosts/origins in production.

### Phase 4: Excel Import/Export Hardening

- Validate uploaded Excel/DAT file structure before processing.
- Show row-level errors for invalid uploads.
- Reject unsupported file types.
- Add duplicate detection during upload.
- Add consistent export templates for reports and collection files.
- Store upload history by agent and timestamp.

### Phase 5: Reporting and Operations

- Add daily, weekly, and monthly collection reports.
- Add agent-wise collection summaries.
- Add account-wise transaction history.
- Add dashboard totals for amount collected, pending balance, new accounts, and active agents.
- Add filters by date, agent, account type, and bank.

### Phase 6: Production Readiness

- Decide production database: PostgreSQL or MySQL.
- Configure backups.
- Add deployment environment settings.
- Add logging for API failures, uploads, and admin actions.
- Add monitoring for server errors.
- Add migration and release checklist.

## 8. Suggested Database Improvements

- Rename models using standard Python class names in future migrations:
  - `downloadexcel` to `DownloadExcel`
  - `reporttoday` to `ReportToday`
  - `agent` to `Agent`
  - `admindata` to `AdminData`
- Use `DateField` or `DateTimeField` instead of storing dates as text.
- Use `BooleanField` for login/admin flags.
- Add indexes on:
  - `AccountNo`
  - `AgentName`
  - `Today`
  - `agent.username`
  - `agent.mobile`
- Add unique constraints where business rules require uniqueness.

## 9. Testing Plan

### Unit Tests

- Model creation and validation.
- Serializer validation.
- Balance calculation behavior.
- Date parsing behavior.

### API Tests

- Account list/detail/create/update/delete.
- Collection save and balance update.
- New account creation.
- Latest accounts by agent.
- Report insert/list/delete.

### Web Tests

- Admin login.
- Agent login.
- Agent create/update/delete.
- Excel upload.
- Report download.

### Data Tests

- Valid Excel upload.
- Invalid Excel upload.
- Duplicate account upload.
- Empty file upload.
- Large file upload.

## 10. Risks and Mitigation

### Risk: Money balance mismatch

Mitigation:

- Use database transactions.
- Keep transaction history.
- Add reconciliation reports.

### Risk: Unauthorized access

Mitigation:

- Add route-level permissions.
- Use hashed passwords.
- Add API authentication.

### Risk: Excel upload corrupts data

Mitigation:

- Validate before saving.
- Process uploads in transactions.
- Keep upload history and rollback support.

### Risk: Production settings are too open

Mitigation:

- Move to environment-based settings.
- Restrict `ALLOWED_HOSTS`, CORS, and debug settings.
- Rotate exposed secrets before deployment.

## 11. Immediate Next Steps

1. Create API documentation for every route in `api/urls.py`.
2. Add authentication and permission checks around admin and agent views.
3. Add validation to mobile collection and new account APIs.
4. Add tests for the main mobile app flows.
5. Improve Excel upload error handling.
6. Move production configuration to environment variables.

## 12. Success Criteria

The project should be considered stable when:

- Admin can reliably manage agents and subscriptions.
- Agents can upload and download Excel files without corrupting data.
- Mobile APIs can add accounts, collect money, and update balances correctly.
- All money-changing actions are validated, logged, and test-covered.
- Production settings are secure and environment-based.
- Reports can be generated by date, agent, and account.
