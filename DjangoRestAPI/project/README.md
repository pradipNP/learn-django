# Django REST API - User Profile CRUD

## Requirements

* Python 3.x
* Django
* Django REST Framework

## Installation

Install dependencies:

pip install django djangorestframework

## Run Migrations

python manage.py makemigrations

python manage.py migrate

## Run Server

python manage.py runserver

## API Endpoints

### List/Create Users

GET /api/users/

POST /api/users/

### Retrieve/Update/Delete User

GET /api/users/<id>/

PUT /api/users/<id>/

DELETE /api/users/<id>/

## Sample JSON

{
"name": "Pradeep",
"email": "[pradeep@gmail.com](mailto:pradeep@gmail.com)",
"city": "Chennai"
}
