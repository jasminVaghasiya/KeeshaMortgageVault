# Keesha Mortgage Vault

## Project abstract

Keesha Mortgage Vault is a mortgage guidance platform for customers exploring
mortgage options and repayment estimates. The planned platform also supports
consultation requests, secure customer document submissions, enquiries, and
staff management of customer-facing services.

## Project structure

- `public/` - public landing and informational pages
- `accounts/` - customer account and profile features
- `mortgages/` - mortgage products and calculator
- `consultations/` - consultation requests
- `documents/` - customer document submission
- `enquiries/` - customer questions and contact requests
- `dashboard/` - staff management dashboard
- `core/` - shared project functionality
- `templates/` - shared HTML templates
- `static/` - source CSS, JavaScript, and images
- `media/` - local development uploads
- `config/` - Django settings and project-level URLs/ASGI/WSGI entry points

## Access plan

Django's built-in user authentication, groups, and permissions are the access
control foundation. This is the initial access plan; feature-specific views and
permissions should be enforced as those features are implemented.
The current app routes are setup placeholders and do not yet enforce this plan;
apply the restrictions before adding customer or management data to them.

| Area | Intended access |
| --- | --- |
| Home, informational pages, mortgage options, and calculator | Public |
| Sign up, sign in, and account recovery | Public entry points |
| Customer profile, consultation requests, enquiries, and document submissions | Signed-in customer; customers may access only their own records |
| Staff dashboard and management actions | Authorized staff only, using staff status and assigned permissions/groups |
| Django admin | Authorized staff/superusers only |

Customer account information planned for implementation: name, email, phone
number, authentication credentials managed by Django, and account status.
Staff access should use Django groups/permissions rather than a separate
administrator credential system. Uploaded customer documents are sensitive;
production access should be mediated by authorized views/private storage rather
than exposing files through a public media URL.

## Local development

Use Python 3.12 and install the pinned dependency:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

The project uses SQLite (`db.sqlite3`) for local development. Set
`DJANGO_SECRET_KEY` in the environment for deployments; the fallback in
settings is only a non-secret development value. Do not commit `.env` files,
database files, virtual environments, or uploaded customer documents.

## Initial verification

```powershell
python manage.py check
python manage.py showmigrations
python manage.py test
```
