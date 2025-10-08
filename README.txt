DJANGO EXPENSE TRACKER API
==========================

A simple Django REST API project to manage users, categories, and expenses.
It allows creating users, adding expense categories, and tracking total expenses.

------------------------------------------------------------
SUPERUSER LOGIN DETAILS
------------------------------------------------------------
Username: gokul
Password: 11
URL: http://127.0.0.1:8000/admin/

HOW TO RUN THE PROJECT
------------------------------------------------------------
1. Open VS Code terminal inside the project folder.

2. Activate the virtual environment:
   Windows:
       venv\Scripts\activate

3. Run migrations:
       python manage.py makemigrations
       python manage.py migrate

4. Start the development server:
       python manage.py runserver

5. Open your browser and visit:
       http://127.0.0.1:8000/

------------------------------------------------------------
API ENDPOINTS
------------------------------------------------------------

1. Register User:
   POST http://127.0.0.1:8000/api/register/

2. Get All Users:
   GET http://127.0.0.1:8000/api/users/

3. Create Category:
   POST http://127.0.0.1:8000/api/categories/

4. Add Expense:
   POST http://127.0.0.1:8000/api/expenses/

5. Expense Summary:
   GET http://127.0.0.1:8000/api/expenses/summary/

AUTHOR
------------------------------------------------------------
Created by: Gokul A R
# Pull request test
