---
title: "Explain SQLite Integration"
source: "https://chatgpt.com/c/6b354e30-3e40-83ec-8b58-d015b130fabb"
created: 2026-12-30T18:32:16.618Z
model: "gpt-6"
format: Markdown
tags:
  - chatgpt
---

# Explain SQLite Integration

## You

I am developing a Smart Company Discovery Platform using Python, Flask, and SQLite.



Explain how SQLite database integration works in my project.



My application stores company information and favorite company records.



Explain:

1. How to create an SQLite database.
2. How to create company and favorites tables.
3. How to insert and retrieve company records.
4. How to save and display favorite companies.
5. How Flask communicates with SQLite.
6. How to handle database errors.

Use simple Python and SQL examples relevant to my project. Explain the concepts in a way suitable for a final-year engineering student.

---

## ChatGPT

Bro, let's understand SQLite integration step by step using your **Smart Company Discovery Platform**. This is an important module because your application needs to store company information and allow users to save their favorite companies.

I'll explain both the concepts and the actual Python code you can use in your Flask project.

### 1. What is SQLite?

SQLite is a lightweight relational database that stores information in a local `.db` file.

In your project, SQLite stores:

- Company details.
- Industry and location information.
- Company descriptions.
- Favorite company records.

**Why SQLite?**

- No separate database server is required.
- Easy to integrate with Python.
- Data is stored permanently.
- Supports SQL queries.
- Suitable for student projects and small applications.

For example, your project can have this structure:

```text
SmartCompanyDiscovery/
│
├── app.py
├── database.db
│
├── templates/
│   ├── index.html
│   ├── companies.html
│   ├── company_details.html
│   └── favorites.html
│
└── static/
    ├── style.css
    └── script.js
```

### 2. How to create an SQLite database

Python provides a built-in module called `sqlite3`.

You don't need to install any additional package.

**Step 1: Import SQLite**

```python
import sqlite3
```

**Step 2: Connect to the database**

```python
conn = sqlite3.connect("database.db")
```

If `database.db` doesn't exist, SQLite automatically creates it.

**Step 3: Create a cursor**

```python
cursor = conn.cursor()
```

A cursor is used to execute SQL queries.

**Step 4: Close the connection**

```python
conn.close()
```

The basic workflow is:

![Interactive card](assets/card-14bbb6c3-71cc-4401-8e2e-ddfa9f8c6171-1.jpg)

> [!NOTE]
> **Card text**
>
> **Python Flask Application**
>
> **SQLite Connection**
>
> **SQL Queries**
>
> **database.db**

### 3. How to create company and favorites tables

Your application requires two main database tables.

#### Table 1: Companies

This table stores information about companies.

| Column | Data type | Purpose |
| --- | --- | --- |
| id | INTEGER | Unique company ID |
| name | TEXT | Company name |
| industry | TEXT | Company industry |
| location | TEXT | Company location |
| description | TEXT | Company description |

SQL query:

```sql
CREATE TABLE IF NOT EXISTS companies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    industry TEXT,
    location TEXT,
    description TEXT
);
```

**Explanation:**

- `CREATE TABLE` creates a new table.
- `IF NOT EXISTS` prevents errors if the table already exists.
- `PRIMARY KEY` uniquely identifies each company.
- `AUTOINCREMENT` automatically generates IDs.
- `NOT NULL` means the company name cannot be empty.

#### Table 2: Favorites

This table stores companies marked as favorites.

| Column | Data type | Purpose |
| --- | --- | --- |
| id | INTEGER | Unique favorite ID |
| company_id | INTEGER | References company ID |

SQL query:

```sql
CREATE TABLE IF NOT EXISTS favorites (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id INTEGER UNIQUE,
    FOREIGN KEY (company_id)
    REFERENCES companies(id)
);
```

Here:

- `company_id` connects the favorite record to the companies table.
- `FOREIGN KEY` establishes a relationship between tables.
- `UNIQUE` prevents the same company from being added twice.

![Interactive card](assets/card-14bbb6c3-71cc-4401-8e2e-ddfa9f8c6171-2.jpg)

> [!NOTE]
> **Card text**
>
> **Database relationship**
>
> **COMPANIES**
>
> | id | name |
> | ---: | --- |
> | 1 | Google |
> | 2 | Microsoft |
> | 3 | Infosys |
>
> company_id references companies.id
>
> **FAVORITES**
>
> | id | company_id |
> | ---: | ---: |
> | 1 | 1 |
> | 2 | 3 |
>
> Google and Infosys are saved as favorites.

#### Complete table creation code

Add this function to your `app.py`:

```python
import sqlite3

def create_tables():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS companies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            industry TEXT,
            location TEXT,
            description TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS favorites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_id INTEGER UNIQUE,
            FOREIGN KEY(company_id)
            REFERENCES companies(id)
        )
    """)

    conn.commit()
    conn.close()

create_tables()
```

`commit()` saves database changes permanently.

### 4. How to insert and retrieve company records

Now let's understand how company information enters your database.

#### A. Insert company records

Suppose you want to add Google to your platform.

```python
import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
    INSERT INTO companies
    (name, industry, location, description)
    VALUES (?, ?, ?, ?)
""", (
    "Google",
    "Technology",
    "Bangalore",
    "Global technology company"
))

conn.commit()
conn.close()
```

**Important concept:**

The `?` symbols are placeholders.

They help safely pass user data into SQL queries and protect against SQL injection.

#### B. Retrieve company records

To display all companies:

```python
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM companies")

companies = cursor.fetchall()

for company in companies:
    print(company)

conn.close()
```

Example output:

```text
(1, 'Google', 'Technology',
 'Bangalore', 'Global technology company')
```

Useful SQL commands:

| SQL command | Purpose |
| --- | --- |
| SELECT | Retrieve records |
| INSERT | Add records |
| UPDATE | Modify records |
| DELETE | Remove records |
| WHERE | Filter records |

#### C. Search companies by industry

For your industry filter feature:

```python
cursor.execute(
    "SELECT * FROM companies WHERE industry = ?",
    ("Technology",)
)

companies = cursor.fetchall()
```

This retrieves only companies belonging to the Technology industry.

### 5. How to save and display favorite companies

This is one of the important functionalities of your project.

Imagine a user visits the company listing page and clicks the **Add to Favorites** button.

Your application should save that company ID in the favorites table.

#### A. Add a company to favorites

```python
def add_favorite(company_id):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO favorites (company_id) VALUES (?)",
            (company_id,)
        )

        conn.commit()

    except sqlite3.IntegrityError:
        print("Company already added to favorites")

    finally:
        conn.close()
```

Example:

```python
add_favorite(1)
```

This saves Google as a favorite if its company ID is 1.

#### B. Retrieve favorite companies

We use an SQL JOIN to retrieve company information from both tables.

```python
def get_favorites():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT companies.*
        FROM companies
        JOIN favorites
        ON companies.id = favorites.company_id
    """)

    favorites = cursor.fetchall()

    conn.close()

    return favorites
```

Why use JOIN?

Because the favorites table only stores the company ID. The JOIN connects that ID with the actual company information.

#### C. Remove a company from favorites

```python
def remove_favorite(company_id):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM favorites WHERE company_id = ?",
        (company_id,)
    )

    conn.commit()
    conn.close()
```

### 6. How Flask communicates with SQLite

Now let's connect everything to Flask.

Flask acts as the backend between your HTML frontend and SQLite database.

For example:

1. User clicks the Add to Favorites button.
2. Frontend sends a request to Flask.
3. Flask receives the company ID.
4. Flask executes an SQL INSERT query.
5. SQLite saves the record.
6. Flask sends a response to the frontend.

#### Flask routes for your project

Add these routes to your `app.py`.

**Route 1: Display companies**

```python
from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

@app.route("/companies")
def companies():

    conn = get_db_connection()

    company_list = conn.execute(
        "SELECT * FROM companies"
    ).fetchall()

    conn.close()

    return render_template(
        "companies.html",
        companies=company_list
    )
```

Here:

- `@app.route("/companies")` defines the URL.
- `get_db_connection()` connects to SQLite.
- `SELECT * FROM companies` retrieves records.
- `fetchall()` gets all matching records.
- `render_template()` sends the data to HTML.

**Route 2: Add favorites**

```python
from flask import redirect, url_for

@app.route("/favorite/<int:company_id>", methods=["POST"])
def favorite(company_id):

    conn = get_db_connection()

    try:
        conn.execute(
            "INSERT INTO favorites (company_id) VALUES (?)",
            (company_id,)
        )

        conn.commit()

    except sqlite3.IntegrityError:
        pass

    finally:
        conn.close()

    return redirect(url_for("companies"))
```

**Route 3: Display favorites**

```python
@app.route("/favorites")
def favorites():

    conn = get_db_connection()

    favorite_list = conn.execute("""
        SELECT companies.*
        FROM companies
        JOIN favorites
        ON companies.id = favorites.company_id
    """).fetchall()

    conn.close()

    return render_template(
        "favorites.html",
        favorites=favorite_list
    )
```

#### How frontend displays the information

Inside `templates/companies.html`:

```html
<h2>Available Companies</h2>

{% for company in companies %}

    <h3>{{ company['name'] }}</h3>

    <p>{{ company['industry'] }}</p>

    <p>{{ company['location'] }}</p>

    <form action="/favorite/{{ company['id'] }}"
          method="POST">

        <button type="submit">
            Add to Favorites
        </button>

    </form>

{% endfor %}
```

Inside `templates/favorites.html`:

```html
<h2>My Favorite Companies</h2>

{% for company in favorites %}

    <h3>{{ company['name'] }}</h3>

    <p>{{ company['industry'] }}</p>

    <p>{{ company['location'] }}</p>

{% endfor %}
```

This is how database information becomes visible on your website.

### 7. How to handle database errors

Database errors can happen during:

- Inserting duplicate records.
- Connecting to a database.
- Executing incorrect SQL queries.
- Accessing missing tables.
- Violating foreign-key constraints.

Python provides exception handling using `try`, `except`, and `finally`.

Example:

```python
import sqlite3

try:

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM companies"
    )

    records = cursor.fetchall()

    print(records)

except sqlite3.Error as e:

    print("Database error:", e)

finally:

    if conn:
        conn.close()
```

**Important:** Initialize `conn = None` before the `try` block so the `finally` block can safely check whether a connection was created.

```python
conn = None

try:
    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM companies")

    records = cursor.fetchall()

except sqlite3.Error as e:
    print("Database error:", e)

finally:
    if conn:
        conn.close()
```

Other useful practices:

1. Always close database connections.
2. Use parameterized SQL queries.
3. Use `commit()` after INSERT, UPDATE and DELETE.
4. Use foreign keys to maintain relationships.
5. Use exception handling to prevent application crashes.
6. Avoid storing passwords or sensitive information as plain text.

---

### 8. Complete database integration workflow

Let's connect all the concepts.

![Interactive card](assets/card-14bbb6c3-71cc-4401-8e2e-ddfa9f8c6171-3.jpg)

> [!NOTE]
> **Card text**
>
> **Smart Company Discovery Platform**
>
> **Frontend**
>
> HTML, CSS, JavaScript
>
> Search companies • Add favorites • View details
>
> HTTP GET / POST requests
>
> **Flask Backend**
>
> app.py
>
> Routes • Validation • Database operations
>
> SQLite queries
>
> **SQLite Database**
>
> database.db
>
> **Companies** · **Favorites**

### 9. Practical implementation task

Let's make sure you understand the database integration before moving to the next module.

Try these tasks in your project:

![Interactive card](assets/card-14bbb6c3-71cc-4401-8e2e-ddfa9f8c6171-4.jpg)

> [!NOTE]
> **Card text**
>
> **Database integration checklist** · [0/10 completed]
>
> - [ ] Import sqlite3 in app.py.
>
> - [ ] Create database.db using sqlite3.connect().
>
> - [ ] Create the companies table.
>
> - [ ] Create the favorites table with a foreign key.
>
> - [ ] Insert at least three sample companies.
>
> - [ ] Retrieve all companies using SELECT.
>
> - [ ] Implement the Add to Favorites functionality.
>
> - [ ] Display favorite companies using JOIN.
>
> - [ ] Implement Remove from Favorites.
>
> - [ ] Test database error handling.

#### 10. Interview and project presentation explanation

If your project guide asks, "How did you integrate SQLite into your application?", you can answer:

> I integrated SQLite with the Flask backend using Python's built-in sqlite3 module. I created two main tables: Companies and Favorites. The Companies table stores company details such as name, industry, location and description. The Favorites table stores the company IDs selected by users.
>
> I used SQL queries such as INSERT to store company information, SELECT to retrieve records, and JOIN to display favorite companies. Flask routes handle frontend requests and communicate with the SQLite database. I also implemented exception handling and parameterized queries to improve database reliability and security.

**Your next step:** Implement the database creation and company insertion first. Once those work, we can connect the favorites functionality to your actual Flask frontend.
