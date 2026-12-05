# Codomax Module 05 – Python Application Development

## Project Title
Student Management REST API

## Project Description
This project is a Python-based Student Management REST API developed using Flask and SQLite. It allows users to manage student records through CRUD operations.

## Technologies Used
- Python
- Flask
- SQLite
- REST API
- JSON

## Features
- Add new student records
- View all student records
- Update student information
- Delete student records
- API Key Authentication
- Input Validation
- SQLite Database Integration

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Home page |
| POST | /students | Add a student |
| GET | /students | View all students |
| PUT | /students/<id> | Update a student |
| DELETE | /students/<id> | Delete a student |

## Project Files
- app.py – Main Flask application
- requirements.txt – Required Python package

## Installation

Install the required package:

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python app.py
```

## Learning Outcomes
- Flask web development
