<div align="center">

# 💼 OJP — Online Job Portal

### A Django-based foundation for connecting job seekers with career opportunities.

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Status](https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge)](https://github.com/AdityaGit8009/OJP)

**[Source Code](https://github.com/AdityaGit8009/OJP)** · **[Report an Issue](https://github.com/AdityaGit8009/OJP/issues)** · **[Developer](https://github.com/AdityaGit8009)**

</div>

---

## 📖 Overview

**OJP (Online Job Portal)** is a web application project built with **Python and Django**. Its goal is to provide a central platform where candidates can discover opportunities and employers can manage recruitment activities.

The project currently serves a public landing page and Django's staff administration site. Candidate and employer workflows are on the roadmap below.

## 🛠️ Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| Language | Python 3 | Server-side programming |
| Framework | Django 5.2 | Routing, application structure, admin and server-side rendering |
| Database | SQLite | Local development database |
| Templates | Django Templates | HTML rendering |
| Front end | Bootstrap 5.3.8 | Local CSS and JavaScript for the landing page |
| Version control | Git & GitHub | Source code management |

## ✅ What Is Currently Available

| Path | What visitors can do |
|---|---|
| `/` | Read the project status and open the source repository, issue tracker or staff administration. |
| `/admin/` | Sign in with a local staff account. A superuser can manage Django users and groups. |

The `index` view in `mainapp` renders `index.html`, which extends the shared `base.html` layout. Django serves the bundled Bootstrap assets during local development.

## 🗺️ Planned Features / Roadmap

| Feature | Description | Status |
|---|---|---|
| Candidate registration and login | Secure authentication for job seekers | Planned |
| Employer accounts | Employer profiles and access controls | Planned |
| Job listings | Create, browse and view opportunities | Planned |
| Search and filters | Search by title, skill, location and category | Planned |
| Job application workflow | Apply to openings and track status | Planned |
| Resume management | Upload and manage candidate resumes | Planned |
| Employer dashboard | Review applicants and manage postings | Planned |
| Candidate dashboard | Manage profile, applications and saved jobs | Planned |
| Notifications | Updates about application progress | Planned |
| Deployment hardening | Production settings and secure hosting | Planned |

## 🏗️ Project Structure

```text
OJP/
├── .github/workflows/django.yml  # Continuous integration
├── jobportal/
│   ├── settings.py               # Installed apps, database and template settings
│   └── urls.py                   # Home and admin routes
├── mainapp/
│   ├── static/                   # Bootstrap CSS and JavaScript
│   ├── templates/
│   │   ├── about.html            # Standalone draft template
│   │   ├── base.html             # Shared navigation, assets and footer
│   │   └── index.html            # Public landing page
│   ├── tests.py                  # Home page, static assets and staff login checks
│   └── views.py                  # Index view
├── db.sqlite3                    # Empty until local migrations run
├── manage.py                     # Django management entry point
└── requirements.txt              # Django dependency
```

## ⚙️ Getting Started

### Prerequisites

- Python 3.12 (used for development and testing)
- Git installed
- `pip` available

### 1. Clone the repository

```bash
git clone https://github.com/AdityaGit8009/OJP.git
cd OJP
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Django

```bash
python -m pip install -r requirements.txt
```

### 4. Initialize the local database

The repository includes an empty SQLite file. Migrations create the tables used by Django authentication, sessions and the admin.

```bash
python manage.py migrate
```

### 5. Run the development server

```bash
python manage.py runserver
```

Open the [local home page](http://127.0.0.1:8000/).

### Access the Django admin

To create the first local administrator, run this command with the virtual environment active.

```bash
python manage.py createsuperuser
```

Sign in with that account at the [local administration site](http://127.0.0.1:8000/admin/).

## Running the checks

```bash
python manage.py check
python manage.py test
```

The tests request the home page, check its templates and Bootstrap files, and follow the staff link to the login screen. GitHub Actions also applies migrations on a fresh runner for pushes and pull requests to `main`.

## 🔁 Proposed User Journey

```mermaid
flowchart LR
    A[Visitor] --> B{Account type}
    B --> C[Job seeker]
    B --> D[Employer]
    C --> E[Find jobs]
    E --> F[Submit application]
    D --> G[Publish jobs]
    G --> H[Review applications]
```

*This diagram shows the planned candidate and employer workflows.*

## 🔒 Security and Production Readiness

The project currently uses development settings, including `DEBUG = True` and a hard-coded Django `SECRET_KEY`. Before deploying publicly:

1. **Rotate the exposed secret key** and load it from an environment variable.
2. Set `DEBUG = False` and configure `ALLOWED_HOSTS`.
3. Move private configuration and credentials out of source control.
4. Keep local account data out of version control and provide a separate deployment database.
5. Define access controls and validation for future candidate and employer features.
6. Run `python manage.py check --deploy` and follow Django's deployment checklist.

**Do not deploy the repository as-is to a public production server.**

## 🤝 Contributions

Suggestions, issues and improvements are welcome. Please use [GitHub Issues](https://github.com/AdityaGit8009/OJP/issues) to report bugs or propose enhancements. If contributing code, use a feature branch and submit a pull request with a short explanation of the changes.

## 👨‍💻 Developer

**Aditya Pratap Vishwakarma**

- **GitHub:** [@AdityaGit8009](https://github.com/AdityaGit8009)
- **LinkedIn:** [Aditya Pratap Vishwakarma](https://www.linkedin.com/in/vish-aditya/)
- **Email:** [adityapratap7391@gmail.com](mailto:adityapratap7391@gmail.com)

---

<div align="center">

**Built with Python and Django · OJP is actively evolving.**

⭐ If you find this project interesting, consider starring the repository!

</div>

### Hosted Django demo

For a personal demo on Vercel, create a dedicated empty PostgreSQL database and connect it to the project as `DATABASE_URL`. Set a generated `OJP_SECRET_KEY` in Vercel's production environment. Django uses the project and deployment hostnames supplied by Vercel. Add extra hostnames with the comma-separated `OJP_ALLOWED_HOSTS` setting.

In a separate local shell, set `OJP_DATABASE_URL` to the hosted database connection string. Run `python manage.py migrate --noinput` once before putting the demo online. Use `python manage.py createsuperuser` to provision staff directly against that database. The public site shows the current portal homepage and staff sign-in. Keep the demo database limited to synthetic or empty records.

Vercel collects the static files for the project and Django admin. The local SQLite database and environment files are excluded from deployment.

For a limited public preview while the database is being provisioned, set `OJP_PUBLIC_PREVIEW=1`. This serves the existing homepage with a preview message and omits the staff routes. Remove that setting and redeploy after configuring PostgreSQL and applying migrations.
