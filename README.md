# Event Registration System

This is a simple Event Registration System built with Django. It allows users to register for events by filling out a form with their details.

## Project Setup

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd event_system
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies:**
   ```
   pip install django
   ```

4. **Run migrations:**
   ```
   python manage.py migrate
   ```

5. **Create a superuser (optional):**
   ```
   python manage.py createsuperuser
   ```

6. **Run the development server:**
   ```
   python manage.py runserver
   ```

## Usage

- Navigate to `http://127.0.0.1:8000/events/register/` to access the event registration form.
- Fill in the required fields and submit the form to register for an event.
- Access the Django admin at `http://127.0.0.1:8000/admin/` to manage event registrations.

## Project Structure

```
event_system/
├── event_system/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── events/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── migrations/
│   │   └── __init__.py
│   ├── models.py
│   ├── templates/
│   │   └── events/
│   │       ├── event_form.html
│   │       └── event_list.html
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── manage.py
└── README.md
```

## Contributing

Feel free to submit issues or pull requests for improvements or bug fixes.