# SMART COMPANY DISCOVERY PLATFORM

## Project Overview
Smart Company Discovery Platform is a web-based application that helps users discover, search, filter, and compare companies based on their industry, location, and company information.

## Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Main Features
1. Search companies by name or keyword.
2. Filter companies by industry.
3. Filter companies by location.
4. View detailed company profiles.
5. Save companies to a favorites list.
6. Compare two different companies.
7. Display a message when no matching companies are found.
8. Store company and favorite information in an SQLite database.

## Project Setup and Execution

1. Install Python 3.10 or newer.
2. Open the project folder in VS Code.
3. Open the terminal in VS Code.
4. Create a virtual environment:

   `py -m venv venv`

5. Activate the virtual environment in Windows PowerShell:

   `.\venv\Scripts\Activate.ps1`

   If PowerShell blocks activation, run:

   `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

   Then activate the environment again.

6. Install the required packages:

   `pip install -r requirements.txt`

7. Start the application:

   `python app.py`

8. Open the application in your browser:

   `http://127.0.0.1:5000`

## Database
The SQLite database is created automatically when the application runs for the first time. Company records included in this project are sample/demo data.

## Project Purpose
This project demonstrates a simple company discovery system with search, filtering, favorites, and company comparison functionality.