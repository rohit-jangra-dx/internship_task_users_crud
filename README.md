# Users API – FastAPI

A simple REST API built using FastAPI to perform basic CRUD (Create, Read, Update, Delete) operations on a users resource.

This project was developed as part of an internship (GenXsys) task.

---

## Features

- Create, read, update, and delete users
- In-memory storage using a hashmap (dictionary)
- Proper HTTP status codes
- Centralized error handling
- Input validation using Pydantic

---

## User Model

Each user contains the following fields:

- `id` (UUID)
- `name` (string, min length 2)
- `email` (valid email address)
- `age` (integer, >= 18)

---

## API Endpoints

| Method | Endpoint | Description |
|------|--------|------------|
| GET | `/users` | Get all users |
| GET | `/users/{user_id}` | Get a user by ID |
| POST | `/users` | Create a new user |
| PUT | `/users/{user_id}` | Update an existing user |
| DELETE | `/users/{user_id}` | Delete a user |

---

## Error Handling

- `404 Not Found` – User not found
- `409 Conflict` – User already exists
- `400 Bad Request` – Invalid input or ID mismatch

Errors are handled using custom domain exceptions mapped to HTTP responses.

---

## Running the Project

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/users-api-fastapi.git
cd users-api-fastapi
