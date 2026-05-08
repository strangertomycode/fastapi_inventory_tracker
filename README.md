# FastAPI Inventory Tracker

A beginner-friendly inventory tracking API built with FastAPI, SQLAlchemy, and PostgreSQL.

## Features

- Create products
- Read all products
- Read single product by ID
- Update products
- Delete products
- PostgreSQL database integration
- SQLAlchemy ORM support

---

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Uvicorn

---

## Installation

Clone the repository:

```bash
git clone <repo-url>
cd fastapi_inventory_tracker
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate virtual environment:

Linux/Mac:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Database Setup

Create a PostgreSQL database.

Update `database.py`:

```python
db_url = "postgresql://username:password@localhost/database_name"
```

---

## Run the Project

```bash
uvicorn main:app --reload
```

Server will start at:

```text
http://127.0.0.1:8000
```

---

## API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

---

## API Endpoints

| Method | Endpoint        | Description        |
| ------ | --------------- | ------------------ |
| GET    | `/`             | Home route         |
| GET    | `/products`     | Get all products   |
| GET    | `/product/{id}` | Get product by ID  |
| POST   | `/product`      | Create new product |
| PUT    | `/product/{id}` | Update product     |
| DELETE | `/product/{id}` | Delete product     |

---

## Example Product JSON

```json
{
  "name": "Laptop",
  "description": "Gaming laptop",
  "price": 75000,
  "quantity": 5
}
```
