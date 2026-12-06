# Student Management REST API

A Python Web Application developed using Flask and SQLite as part of Codomax Digital Solutions – Module 05.

## Technologies Used
- Python
- Flask
- SQLite
- REST API
- JSON

## Features
- Add student details
- View all students
- Update student details
- Delete student details
- API Key Authentication
- Input Validation
- SQLite Database Integration

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home |
| POST | `/students` | Add student |
| GET | `/students` | View students |
| PUT | `/students/<id>` | Update student |
| DELETE | `/students/<id>` | Delete student |

## Installation

Install the required package:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python app.py
```

## Authentication

Protected endpoints require an API key in the request header:

`X-API-Key: your-api-key`

For local demonstration, the application uses a demo key. Set the `API_KEY` environment variable to configure your own key.

## Learning Outcomes
- Understanding Flask web development
- Working with SQLite databases
- Performing CRUD operations
- Developing REST APIs
- Implementing authentication
- Validating user input

## Project
Codomax Digital Solutions – Python Internship  
Module 05: Python Application Development
