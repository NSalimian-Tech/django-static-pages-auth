Django Authentication System Integration
This project demonstrates the integration of a functional Authentication App into a Django web application. The main goal was to implement user access control and dynamic navigation across 4 static pages.

Features Implemented
Custom User Registration: Utilizing Django's UserCreationForm.

Secure Authentication: Complete Login and Logout flow.

Access Control: Using the @login_required decorator to protect private routes.

Dynamic UI: A responsive navbar (DaisyUI) that toggles between guest and authenticated states.

Technical Implementation
1. View Protection
Following the homework requirements, we ensured that the Home page remains public, while About, Services, and Contact pages are restricted.

Python
# static_pages_templates/views.py
from django.contrib.auth.decorators import login_required

@login_required
def about(request):
    # This view now checks for an active session
    return render(request, 'static_pages_templates/about.html', ctx)
2. Navbar Logic
We discarded the standalone landing page and moved the authentication links directly into the global navigation bar in base.html.

HTML
{% if user.is_authenticated %}
    <li class="text-primary">Hi, {{ user.username }}</li>
    <li><a href="{% url 'logout' %}" class="btn btn-error">Logout</a></li>
{% else %}
    <li><a href="{% url 'login' %}">Login</a></li>
    <li><a href="{% url 'register' %}">Register</a></li>
{% endif %}
3. Redirection Settings
Configured the following constants in settings.py to manage the authentication flow:

LOGIN_URL = 'login'

LOGIN_REDIRECT_URL = 'home'

LOGOUT_REDIRECT_URL = 'home'

## Project Screenshots

Below are the visual proofs of the implemented features:

### 1. Public Access (Guest State)
The home page is accessible to everyone. The navbar displays "Login" and "Register" options.
![Home Page Anonymous](./screenshots/home_anonymous.png)

### 2. Authentication Forms
The custom login interface for existing users.
![Login Page](./screenshots/login_page.png)

### 3. Access Restriction & Redirect
This screenshot shows the system blocking an unauthenticated user trying to access the /about/ page. Note the ?next=/about/ parameter in the URL bar, confirming the successful redirect.
![Access Restricted](./screenshots/access_restricted.png)

### 4. Authenticated State
The view after a successful login. The navbar now displays a personalized greeting and the "Logout" button.
![Home Page Authenticated](./screenshots/home_authenticated.png)

###Setup Instructions
Clone this repository.

Activate your virtual environment.

Install requirements: pip install django.

Apply migrations: python manage.py migrate.

Run the server: python manage.py runserver.