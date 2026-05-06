# Multi-Tenant SaaS Demo: Total Silo Architecture

A robust demonstration of a **Multi-Tenant SaaS** architecture using the **Total Silo Model** (schema-based isolation) built with Python and Django. This project showcases how to securely isolate tenant data while maintaining a shared codebase.

## 🚀 Overview

In a Multi-Tenant environment, data isolation is paramount. This project implements the **Silo Isolation Model**, where each tenant has its own dedicated PostgreSQL schema. This approach ensures:
- **Maximum Security**: Zero data leakage between tenants.
- **Scalability**: Easier database management and backup per tenant.
- **Performance**: Improved query performance by keeping tenant datasets smaller.

### 🏗️ Infrastructure Setup

![Infrastructure Setup](image.png)

The project is designed to be fully compatible with modern cloud database providers like **Supabase**. The image above illustrates the initial configuration for the `saas-silo-total` project, emphasizing security features such as:
- **Enable Data API**: Seamless RESTful API access for the public schema.
- **Automatic RLS (Row Level Security)**: An additional layer of security to ensure that even within a shared database environment, data access is strictly controlled at the row level when necessary.
- **Americas Region**: Optimizing latency for users across the continent.

## ✨ Key Features

- **Dynamic Tenant Management**: Automates the creation of new database schemas and domains for every new client.
- **Silo Data Isolation**: Uses `django-tenants` to route requests to the correct schema based on the hostname or context.
- **Automatic Schema Migration**: Shared models are automatically migrated across all tenant schemas.
- **Context Switching**: Demonstration of safe context switching for background tasks or cross-tenant operations.
- **Extensible Architecture**: Ready to be integrated with features like subdomains, custom domains, and tenant-specific settings.

## 🛠 Tech Stack

- **Framework**: [Django 6.0](https://www.djangoproject.com/)
- **Multi-Tenancy**: [django-tenants](https://github.com/django-tenants/django-tenants)
- **Database**: PostgreSQL (via `psycopg2-binary`)
- **Environment Management**: `python-dotenv`

## 📂 Project Structure

```text
├── clients/              # Tenant management (Client & Domain models)
├── sales/                # Sample tenant-specific app (Siloed data)
├── saas_silo_total/      # Main project configuration & settings
├── demo.py               # Executable script demonstrating isolation logic
├── manage.py             # Django management script
└── requirements.txt      # Project dependencies
```

## ⚙️ Key Configurations (`settings.py`)

To make the Total Silo architecture work, several critical settings must be configured using `django-tenants`:

### 1. App Separation (Shared vs. Tenant)
Apps are strictly divided into those that exist in the `public` schema and those that exist inside each tenant's schema:

```python
# Public apps for architecture multi-tenants, shared apps.
SHARED_APPS = (
    'django_tenants',  # Required for routing and tenant management
    'clients',         # Our App Manager (Tenant & Domain models)
    'django.contrib.contenttypes',
    'django.contrib.auth',
    # ...
)

# Standalone apps (They reside within each client's schema, e.g., 'loja_alpha')
TENANT_APPS = (
    'django.contrib.contenttypes',
    'django.contrib.auth',
    'sales',           # Our siloed App
)

INSTALLED_APPS = list(SHARED_APPS) + [app for app in TENANT_APPS if app not in SHARED_APPS]
```
* **`SHARED_APPS`**: Global models, admin, and the tenant management system itself.
* **`TENANT_APPS`**: Business logic that holds isolated data (like `sales`).

### 2. Tenant Models Definition
Django needs to know which models handle the tenant lifecycle and routing:

```python
TENANT_MODEL = "clients.Client" # Model that represents the Tenant
TENANT_DOMAIN_MODEL = "clients.Domain" # Model that maps the URL/domain to the Tenant
```

### 3. Middleware & Routing
To route requests dynamically based on the domain (e.g., `alpha.localhost` -> `loja_alpha` schema):

```python
MIDDLEWARE = [
    'django_tenants.middleware.main.TenantMainMiddleware', # MUST be at the top
    # ...
]

DATABASE_ROUTERS = (
    'django_tenants.routers.TenantSyncRouter', # Synchronizes queries to the correct schema
)

DATABASES = {
    'default': {
        'ENGINE': 'django_tenants.postgresql_backend', # Overrides the default backend to support schemas
        # ...
    }
}
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- PostgreSQL Database

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/demonstrativo-saas-multi-tenant.git
   cd demonstrativo-saas-multi-tenant
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Linux/macOS:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables:**
   Create a `.env` file in the root directory and add your database credentials:
   ```env
   DB_NAME=your_db_name
   DB_USER=your_db_user
   DB_PASSWORD=your_db_password
   DB_HOST=localhost
   DB_PORT=5432
   ```

5. **Apply Migrations:**
   ```bash
   python manage.py migrate_schemas --shared
   ```

## 🧪 Running the Demonstration

The project includes a `demo.py` script that simulates a complete lifecycle:
1. Creating the public schema (Shared/Admin data).
2. Provisioning multiple tenants (`Loja Alpha` and `Loja Beta`).
3. Switching contexts to populate siloed data.
4. Verifying that data in `Loja Alpha` is completely invisible to `Loja Beta`.

To run it:
```bash
python demo.py
```

## 🛡️ License

This project is open-source and available under the [MIT License](LICENSE).

---
*Built for learning and demonstrating secure SaaS architectures.*
