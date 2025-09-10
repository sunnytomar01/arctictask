# Hello Django Project

This is a simple Django project that demonstrates a "Hello World" application. The application includes a form that allows users to submit their name, and upon submission, it displays a greeting message.

## Project Structure

```
hello_django_project/
├── hello_world_app/          # The main application directory
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py              # Contains the form class
│   ├── migrations/
│   │   └── __init__.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py               # URL patterns for the app
│   ├── views.py              # View functions for handling requests
│   └── templates/
│       └── hello_world_app/
│           └── hello.html    # HTML template for the form
├── hello_django_project/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py           # Project settings and configuration
│   ├── urls.py               # URL patterns for the entire project
│   └── wsgi.py
├── manage.py                  # Command-line utility for the project
└── README.md                  # Project documentation
```

## Installation

1. Clone the repository or download the project files.
2. Navigate to the project directory.
3. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
4. Install the required packages:
   ```
   pip install django
   ```
5. Run the migrations:
   ```
   python manage.py migrate
   ```
6. Start the development server:
   ```
   python manage.py runserver
   ```

## Usage

- Open your web browser and go to `http://127.0.0.1:8000/hello/` to access the "Hello World" application.
- Enter your name in the form and submit to see the greeting message.

## License

This project is licensed under the MIT License.