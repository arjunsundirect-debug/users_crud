# users_crud

# User CRUD API

A RESTful User Management API built using FastAPI, SQLAlchemy, and PostgreSQL. This project demonstrates CRUD (Create, Read, Update, Delete) operations with database integration and automatic API documentation.

# Features

- Create a new user
- Retrieve all users
- Retrieve a user by ID
- Update user details
- Delete a user




# Prerequisites

Before running the project, ensure the following are installed:

- Python 3.10+
- PostgreSQL


# Installation

# Clone the Repository

git clone https://github.com/your-username/users-crud.git
cd users-crud

# Create a Virtual Environment

python -m venv venv

# Activate the Virtual Environment

Windows

venv\Scripts\activate


Linux/macOS


source venv/bin/activate


# Install Dependencies

pip install -r requirements.txt

# Database Configuration

Create a '.env' file in the project root:

DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=userdata


# Running the Application

Start the FastAPI server:

python -m uvicorn app.main:app --reload


Server will start at:

http://127.0.0.1:8000

# API Documentation

Swagger UI:

http://127.0.0.1:8000/docs




# API Endpoints

# Create User

POST `/users`

Request Body:

`json
{
  "name": "Arjun",
  "email": "arjun@example.com",
  "age": 25
}
`

# Get All Users

GET `/users`

# Get User By ID

GET `/users/{user_id}`

# Update User

PUT `/users/{user_id}`

Request Body:

`json
{
  "name": "Arjun Singh",
  "email": "arjun@example.com",
  "age": 26
}
`

# Delete User

DELETE `/users/{user_id}`

# Example Response

`json
{
  "id": 1,
  "name": "Arjun",
  "email": "arjun@example.com",
  "age": 25
}
`



# Author
Arjun

