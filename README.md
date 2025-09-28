# Blog CRUD App

A simple blog application built with Django. This project demonstrates how to create, read, update, and delete blog posts with basic user authentication and authorization features.

## Features

- User registration and login
- Post creation, viewing, updating, and deletion
- User-specific post management (only authors can edit or delete their posts)
- Clean and minimalistic design with basic CSS

## Technologies Used

- Python 
- Django 
- SQLite (or any preferred DB)
- HTML, CSS (for styling)

## Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/olzhasgenZ/blog-crud-app.git
   cd blog_crud

2. Create a virtual environment and activate it:

    python3 -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`


3. Install dependencies:

    pip install -r requirements.txt


4. Run migrations:

    python manage.py migrate


5. Create a superuser (optional, for admin access):

    python manage.py createsuperuser


6. Run the development server:

    python manage.py runserver


7. Open the app in your browser: http://127.0.0.1:8000/


Usage:

Visit the homepage to view existing posts.

Logged-in users can create new posts, edit them, or delete their own posts.

Navigate to /accounts/login/ for authentication and registration.