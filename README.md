# Inventory API

A complete inventory management system built with Django and MySQL.

## Features

- Product management
- Stock tracking
- Supplier management
- Order management
- Warehouse management
- Barcode scanning
- Low stock alerts
- Reporting and analytics

## Installation

```bash
git clone git@github.com:elojorge/inventory-api.git
cd inventory-api
pip install -r requirements.txt
python manage.py migrate
```

## Running

```bash
python manage.py runserver
```

## API Endpoints

- `GET /api/products/` - List products
- `POST /api/products/` - Create product
- `GET /api/products/{id}/` - Get product
- `PUT /api/products/{id}/` - Update product
- `DELETE /api/products/{id}/` - Delete product
- `GET /api/stock/` - Stock levels
- `POST /api/orders/` - Create order

## Tech Stack

- Django 4.2
- Django REST Framework
- MySQL
- Celery (async tasks)

## License

MIT License
