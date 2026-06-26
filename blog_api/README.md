# Blog Management API (Django REST Framework)

A production-ready RESTful Blog Management API built using Django REST Framework (DRF). The API enables users to register, authenticate using JWT, create and manage blog posts, comment on posts, like posts, and perform advanced search, filtering, ordering, and pagination.

This project follows REST API best practices with secure authentication, custom permissions, serializers, ViewSets, routers, and ORM-based database operations.

## Features

- User Registration
- JWT Authentication (Login & Refresh Tokens)
- Like and Comment System
- User-specific Permissions
- Search Functionality
- Filtering & Ordering
- Pagination
- Django ORM
- RESTful API Design
- Postman Tested

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite (can be switched to PostgreSQL)
- JWT Authentication (Simple JWT)
- Postman

## API Endpoints

- POST `/api/register/`
- POST `/api/token/`
- POST `/api/token/refresh/`
- GET `/api/posts/`
- POST `/api/posts/`
- GET `/api/posts/{id}/`
- PUT `/api/posts/{id}/`
- DELETE `/api/posts/{id}/`
- POST `/api/posts/{id}/like/`
- POST `/api/posts/{id}/comment/`

## Skills Demonstrated

- Django REST Framework
- REST API Development
- Authentication & Authorization
- ModelViewSet
- Generic Views
- Serializers
- Custom Permissions
- Django ORM
- API Testing with Postman

