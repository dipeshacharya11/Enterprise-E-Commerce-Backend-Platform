# iTechStore — Enterprise E-Commerce Backend Platform

A full-featured e-commerce web application built with **Django 5.2**. It powers
an online technology store ("iTechStore") with a product catalog, shopping cart,
user authentication, a custom admin panel, and an advanced sales & promotions
management system.

---

## ✨ Features

- **User authentication** — registration, login/logout, and user profiles.
- **Product catalog** — products, categories, and brands with auto-generated
  slugs, images, stock status, and pricing.
- **Shopping cart** — session- and user-based carts with AJAX add/update/remove
  and clear actions, plus legacy form-based fallbacks.
- **Custom admin panel** — a tailored admin UI (at `/admin/`) for managing
  products, categories, brands, users, orders, hero banners, promotions, and
  site configuration, alongside the standard Django admin (at `/django-admin/`).
- **Hero carousel banners** — fully editable homepage banners with configurable
  auto-slide interval, arrows, dots, and flexible redirect targets.
- **Sales & promotions** — rich sale types (percentage, fixed amount, BOGO,
  bundle, flash sale, clearance, seasonal, free shipping, loyalty/student
  discounts, and more), sale campaigns, usage logs, and performance analytics.
- **Site configuration** — global settings for site name, tagline, and
  responsive product grid layout.

---

## 🧱 Project Structure

```
authtry/
├── authtry/                # Project config (settings, urls, wsgi, asgi)
├── authtryapp/             # Core app: auth, catalog, cart, banners, admin panel
│   ├── models.py           # Brand, Category, Product, Cart, CartItem, etc.
│   ├── views.py            # Storefront views
│   ├── admin_views.py      # Custom admin panel views
│   ├── cart_views.py       # Cart (AJAX + legacy) views
│   ├── forms.py            # Registration & model forms
│   ├── management/commands # Custom management commands
│   ├── templates/          # HTML templates
│   └── static/             # App static assets
├── sales_management/       # Advanced sales, campaigns & analytics app
├── static/                 # Project-level static files
├── staticfiles/            # Collected static files (collectstatic output)
├── media/                  # Uploaded media (products, brands, banners, etc.)
├── db.sqlite3              # SQLite database (development)
└── manage.py
```

### Key apps

| App | Responsibility |
|-----|----------------|
| `authtryapp` | Authentication, product catalog, cart, hero banners, custom admin, site config |
| `sales_management` | Sale categories, product-sale assignments, campaigns, usage logs, performance metrics, notifications |

### Core models

- **authtryapp:** `Brand`, `Category`, `Product`, `Cart`, `CartItem`,
  `SectionHeading`, `ProductPromotion`, `SaleCategory`, `HeroBanner`,
  `FeaturedProduct`, `SiteConfiguration`
- **sales_management:** `SaleCategory`, `ProductSaleAssignment`, `SaleUsageLog`,
  `SalePerformanceMetrics`, `SaleCampaign`, `SaleNotification`

---

## 🚀 Getting Started

### Prerequisites

- Python 3.12+ (developed/tested on Python 3.14)
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/dipeshacharya11/Enterprise-E-Commerce-Backend-Platform.git
cd Enterprise-E-Commerce-Backend-Platform

# 2. (Recommended) create and activate a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# 3. Install dependencies
pip install "Django>=5.2" Pillow
```

> `Pillow` is required for the image fields used by products, brands, categories,
> and hero banners.

### Database setup

```bash
python manage.py migrate
python manage.py createsuperuser
```

### Run the development server

```bash
python manage.py runserver 8000
```

Then open **http://127.0.0.1:8000/**.

| URL | Description |
|-----|-------------|
| `/` | Storefront home page |
| `/login/`, `/register/`, `/profile/` | User auth & profile |
| `/products/`, `/categories/`, `/brands/`, `/sales/` | Catalog browsing |
| `/cart/` | Shopping cart |
| `/admin/` | Custom admin panel |
| `/django-admin/` | Standard Django admin |

---

## 🛠️ Management Commands

Useful custom commands (run via `python manage.py <command>`):

- `create_categories` — seed sample categories
- `create_sample_banners` — seed hero banners and default site configuration
- `cleanup_carts` — remove stale/abandoned carts
- `manage_sales` / `sales_admin` — advanced sales management operations
- `create_migrations` — make & apply migrations for the core app

---

## ⚙️ Configuration Notes

- **Database:** SQLite (`db.sqlite3`) by default — suitable for development.
- **Static files:** served from `static/`; collected into `staticfiles/` via
  `python manage.py collectstatic`.
- **Media files:** uploaded to `media/` and served in `DEBUG` mode.
- **Settings module:** `authtry.settings`.

> ⚠️ The default settings ship with `DEBUG = True` and an insecure `SECRET_KEY`.
> Set a strong secret key, disable debug, and configure `ALLOWED_HOSTS` before
> any production deployment.

---

## 📄 Additional Documentation

- `ADMIN_GUIDE.md` — guide to using the admin panel.
- `HERO_BANNER_GUIDE.md` — guide to managing hero carousel banners.
