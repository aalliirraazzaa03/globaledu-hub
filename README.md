# GlobalEdu Hub - Enterprise LMS

GlobalEdu Hub is a massive, enterprise-level Django web application designed for universities and corporate learning platforms.

## Key Features
- **Sophisticated User Management**: Multi-role support (Admin, Teacher, Student, Guest) with custom user profiles.
- **Holistic Course Management**: Categories, courses, hierarchical modules, and diverse lesson types (Video, Text, PDF).
- **Secure Financials**: Subscription plans and enrollment tracking with payment status management.
- **Robust Assessments**: Integrated quiz and assignment systems with grading and feedback.
- **Unified Communication**: Internal messaging, course forum threads, and user notifications.
- **Actionable Analytics**: Page view tracking, course progress metrics, and feedback loops.
- **System Integrity**: Site-wide configuration and detailed audit logging.

## Tech Stack
- **Backend**: Django 4.2+
- **Database**: SQLite (default), PostgreSQL ready
- **API**: Django Rest Framework (DRF) with JWT
- **Design**: Vanilla CSS with modern aesthetics (Glassmorphism, Tailwind-like utility structure)

## Installation & Setup

1. **Activate Virtual Environment**
   ```bash
   .\venv\Scripts\activate
   ```

2. **Run Migrations**
   ```bash
   python manage.py migrate
   ```

3. **Access Admin Panel**
   - **Username**: `admin`
   - **Password**: `admin123`
   - **URL**: `http://127.0.0.1:8000/admin/`

4. **Run the Server**
   ```bash
   python manage.py runserver
   ```

## Project Structure
- `users/`: Authentication and profiles.
- `courses/`: Core LMS logic (courses/modules/lessons).
- `enrollment/`: Subscriptions and student enrollment.
- `assessments/`: Quizzes and assignments.
- `communication/`: Chat, forums, and notifications.
- `analytics/`: Dashboards and reporting metrics.
- `core_hub/`: Site settings and audit logs.
- `config/`: Project settings and routing.
