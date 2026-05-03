# Django Restaurants Directory (CRUD & Search)

A Django project demonstrating full CRUD (Create, Read, Update, Delete) operations and search functionality using Django's built-in ORM and `ModelForm`. This application serves as a city restaurant directory.

## Problem Statement
The goal of this project is to implement a robust web application tailored for managing and viewing local restaurants. It fulfills the following requirements:
1. **Database Modeling:** Designing a `Restaurant` model to store essential details: Name, Specialization, Address, Website, and Phone number.
2. **Data Management (CRUD):** Implementing user-friendly interfaces to dynamically Add, Edit, and Delete restaurant records directly from the frontend.
3. **Dynamic Listing:** Displaying all registered restaurants in a structured, readable HTML table.
4. **Search Engine:** Enabling users to filter restaurants by culinary specialization (e.g., "італійська", "французька") using GET parameters and case-insensitive partial text matching (`icontains`).

## Technology Stack
- **Backend:** Python 3.14+, Django 6.0+
- **Frontend:** HTML5 with custom inline CSS styling for a clean layout
- **Database:** SQLite3 (`Restaurant` model)
- **Logic:** Function-Based Views (FBV), Django `forms.ModelForm`, Django ORM

## Architecture Overview
The application is built within a dedicated `restaurants` app, showcasing a highly cohesive and modular design:
1. **Model-Driven Forms (`forms.py`)**: Leveraging Django's `ModelForm` to automatically generate HTML forms based on the `Restaurant` model. This drastically simplifies data validation and saving processes.
2. **CRUD Views (`views.py`)**: Dedicated function-based views handling both `GET` and `POST` requests. Safe data retrieval is ensured using `get_object_or_404`, and state-changing actions (POST, DELETE) strictly follow standard HTTP practices via Django redirect flows.
3. **Integrated Search**: The listing view intelligently handles optional `?q=...` URL parameters to dynamically switch between rendering the entire database or a filtered subset based on restaurant specialization.

## Project Structure
```text
.
├── restaurants/          # Core application
│   ├── forms.py          # RestaurantForm (ModelForm implementation)
│   ├── models.py         # Restaurant database model
│   ├── urls.py           # App-level routing mapping for CRUD endpoints
│   ├── views.py          # FBVs for listing, creating, updating, and deleting
│   ├── templates/        # App specific templates
│   │   └── restaurants/        
│   │       ├── restaurant_list.html           # Main dashboard and search UI
│   │       ├── restaurant_form.html           # Shared Add/Edit form UI
│   │       └── restaurant_confirm_delete.html # Safety confirmation UI
│   └── migrations/       # Database schema history
├── config/               # System-wide configuration (project root)
│   ├── settings.py       # App registration
│   └── urls.py           # Root routing mapping to restaurants.urls
├── db.sqlite3            # SQLite database
└── manage.py             # Django management script
```

## How to Run Locally

1. Clone the repository or navigate to the project folder.
2. Create and activate a virtual environment (optional but highly recommended):
   ```bash
   python -m venv .venv
   # For Windows:
   .venv\Scripts\activate
   # For macOS/Linux:
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install django
   ```
4. Apply migrations to set up the `Restaurant` database table:
   ```bash
   python manage.py makemigrations restaurants
   python manage.py migrate
   ```
5. Start the development server:
   ```bash
   python manage.py runserver
   ```
6. Open your browser to explore the features:
   - **Main Dashboard & Search:** `http://127.0.0.1:8000/restaurants/`
   - **Add New Restaurant:** Click the "+ Додати ресторан" button on the main page.
   - **Edit / Delete:** Use the action links provided next to each restaurant in the table.