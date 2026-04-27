# Django School Timetable System

A dynamic, fully customizable school timetable system built with Django.

## Features
- **Admin Controlled**: Control visibility, ordering, and data directly from the Django Admin.
- **Dynamic Frontend**: Generates a beautiful notebook-style timetable grid automatically based on active models.
- **Customizable UI Settings**: Change table styles, toggle teacher names/values, and enable compact mode directly from the Admin Panel without touching CSS.

## Setup Instructions

1. **Activate Virtual Environment** (if applicable):
   ```bash
   source venv/bin/activate
   ```

2. **Install Dependencies**:
   ```bash
   pip install django
   ```

3. **Navigate to Project Directory**:
   ```bash
   cd school
   ```

4. **Run Migrations** (already done if you followed the prompt output, but good for reference):
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Preload Sample Data** (Optional, but recommended for testing):
   ```bash
   python manage.py preload_data
   ```

6. **Create a Superuser** (if not already created):
   ```bash
   python manage.py createsuperuser
   ```
   *(A default admin user is already created with username: `admin` and password: `admin`)*

7. **Run the Server**:
   ```bash
   python manage.py runserver
   ```

## Usage
- Open `http://127.0.0.1:8000/` to view the timetable.
- Open `http://127.0.0.1:8000/admin/` to manage Standards, Divisions, Subjects, Teachers, Timetable rows, and global Site Settings.
