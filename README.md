# 🐶 Pet Gallery Tracker API

## 📌 Objective

This project is a **backend REST API service** built using **Django** and **Django REST Framework**.

It allows users to:

* Authenticate (register & login)
* Fetch dog images from an external API
* Save and manage favorite dog images

⚠️ This is a **backend-only implementation** (no UI), as per assignment requirements.

---

## 🚀 Tech Stack

* Python
* Django
* Django REST Framework
* SQLite (default database)
* JWT Authentication
* External API: https://dog.ceo/dog-api/

---

## ⚙️ Setup Instructions

```bash
# Clone repository
git clone https://github.com/ratnamanasa-02/Pet_Gallery.git
cd pet_gallery_backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Run server
python manage.py runserver
```

Server will run at:

```
http://127.0.0.1:8000/
```

---

## 🔐 Authentication

Uses **JWT (JSON Web Token)** authentication.

### Register User

```
POST /api/register/
```

Request:

```json
{
  "username": "user1",
  "password": "password123"
}
```

---

### Login

```
POST /api/login/
```

Request:

```json
{
  "username": "user1",
  "password": "password123"
}
```

Response:

```json
{
  "refresh": "token",
  "access": "token"
}
```

👉 Use token in headers:

```
Authorization: Bearer <access_token>
```

---

## 🌐 External API Integration

This project integrates with the Dog API:
https://dog.ceo/dog-api/documentation/

### Fetch Random Dog Image

```
GET /api/dogs/random/
```

Response:

```json
{
  "image_url": "https://...",
  "breed": "husky"
}
```

---

### Fetch Dog by Breed

```
GET /api/dogs/breed/{breed}/
```

Example:

```
GET /api/dogs/breed/husky/
```

---

## ❤️ Favorites API (Authenticated)

### Add Favorite

```
POST /api/favorites/
```

```json
{
  "image_url": "https://...",
  "breed": "husky",
  "notes": "Very cute dog",
  "tags": ["fluffy", "white"]
}
```

---

### Get All Favorites (Paginated)

```
GET /api/favorites/
```

Supports:

```
?page=1
?page_size=5
?tags=fluffy
?ordering=created_at
?ordering=-created_at
```

---

### Get Single Favorite

```
GET /api/favorites/{id}/
```

---

### Update Favorite

```
PUT /api/favorites/{id}/
```

---

### Delete Favorite

```
DELETE /api/favorites/{id}/
```

---

## ⚡ Features Implemented

* User Registration & Login (JWT Authentication)
* External API Integration (Dog API)
* Favorites CRUD (Create, Read, Update, Delete)
* User-specific data isolation
* Pagination for large datasets
* Filtering by tags
* Ordering support
* Input validation
* Error handling (503 for external API failures)

---

## ⚠️ Important Notes

* External API data is **not stored** unless saved as a favorite
* SQLite does **not support JSONField contains lookup**, so tag filtering is handled in Python
* For production, PostgreSQL is recommended

---

## 🧠 Design Decisions

* Used **service layer (`services.py`)** for external API calls
* Used **JSONField** for flexible tag storage
* Used **DRF Generic Views** for clean and scalable API design
* Implemented **pagination** to improve performance
* Added **error handling** to ensure reliability

---

## 🧪 API Testing Flow

1. Register a user
2. Login and obtain JWT token
3. Fetch dog images (public endpoints)
4. Add favorites (authenticated)
5. Perform CRUD operations on favorites

---

## 📦 Deliverables

* Complete Django REST API implementation
* Clean project structure
* README with setup and API documentation

---
