Online Voting System – Web Application

A secure Django-based web application that enables administrators to create elections and candidates, and allows authenticated users to cast votes securely while enforcing voting integrity rules.

🔗 **Live Demo:** https://online-voting-system-nf9f.onrender.com/

---

## Features

1. Web Application
   i. Authentication and access control
   - User login and logout
   - Authenticated voting access

   ii. Election management
   - Admin-managed elections and candidates
   - Centralized Django admin interface

   iii. Voting system
   - One-vote-per-user enforcement
   - Secure vote submission logic
   - Results aggregation and display

   iv. Deployment & infrastructure
   - PostgreSQL-backed relational database
   - Deployed on Render with CI/CD

---

## Tech Stack

1. Backend: Python, Django
2. Database: PostgreSQL
3. Deployment: Render
4. Version Control: Git & GitHub
5. Authentication: Django Authentication System

---

## Screenshots

## Homepage

![Home Page](screenshots/homepage.png)

## Admin Panel

![Election Dashboard](screenshots/admin_view_candidate_list_election_detail.png)

## Voting Page

![Voting Page](screenshots/voting_page.png)

## Results Page

![Results Page](screenshots/results_page.png)

---

## Local Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/sojiidowu/Online-Voting-System.git
   cd online_voting_system
   ```
2. Install Dependencies (pipenv install)
3. Activate the virtual environment (pipenv shell)
4. Configure environment variables (.env)
5. Run migrations (python manage.py migrate)
6. Start the development server (python manage.py runserver)

---

## Security Notes

- `DEBUG` is disabled in production
- Sensitive credentials are stored in environment variables
- Authentication is required for all voting operations

---

## Purpose of the Project

This project was built to design and implement a secure, real-world online voting system while strengthening backend engineering skills using Django and PostgreSQL.
It focuses on:

- Enforcing voting integrity through one-vote-per-user rules
- Modeling relational data for elections, candidates, and votes
- Managing authenticated user actions securely
- Deploying a production-ready Django application with CI/CD

The goal was to simulate a simplified but realistic electronic voting platform while gaining hands-on experience with backend architecture, database design, authentication, and deployment.

The current version supports single-position elections, with all candidates contesting for the same office.

---

## Future Improvements

- REST API integration
- Improved UI/UX
- Vote result analytics
- Email verification
