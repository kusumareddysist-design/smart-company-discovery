---
title: "Testing and Debugging"
source: "https://chatgpt.com/c/6b354e78-a678-83e8-b551-9b7540cecef6"
created: 2026-12-30T18:33:29.010Z
model: "gpt-6"
format: Markdown
tags:
  - chatgpt
---

# Testing and Debugging

## You

I have developed a Smart Company Discovery Platform using Python, Flask, SQLite, HTML, CSS, and JavaScript.



The application includes:

- Company search
- Industry and location filters
- Company details
- Favorites functionality
- Comparing two companies
- Input validation

Help me understand how to test and debug this application.



Explain:

1. How to test company search.
2. How to test industry and location filters.
3. How to test the favorites feature.
4. How to test company comparison.
5. How to handle invalid inputs and errors.
6. How to test Flask routes and SQLite database operations.
7. Common bugs and how to fix them.

Use practical examples and explain everything in simple language suitable for a final-year engineering project demonstration.

---

## ChatGPT

Bro! 🔥 Testing and debugging is one of the most important stages of your **Smart Company Discovery Platform**. During your final-year project demonstration, you should be able to show that every feature works correctly, handles incorrect inputs, and retrieves accurate information from SQLite.

Let's understand everything step by step using your actual project.

### 1. Understanding testing and debugging

**Testing** means checking whether each feature of your application works as expected.

**Debugging** means identifying the reason for an error and correcting it.

For example:

- Testing: Search for Google and check whether its details appear.
- Debugging: If Google does not appear, investigate the Flask route or SQL query causing the problem.

##### Testing workflow

![Interactive card](assets/card-a9e96191-a3bc-468c-bde2-c62242c5e351-1.jpg)

> [!NOTE]
> **Card text**
>
> **1. Open the Flask application**
>
> **2. Enter test inputs**
>
> **3. Execute application features**
>
> **4. Check Flask and SQLite results**
>
> **5. Verify expected output**

### 2. How to test company search

The company search feature allows users to search for companies using their names.

##### Example

Suppose your SQLite database contains:

| Company | Industry | Location |
| --- | --- | --- |
| Google | Technology | Hyderabad |
| Microsoft | Technology | Bangalore |
| Infosys | IT Services | Chennai |
| TCS | IT Services | Hyderabad |

**Testing procedure:**

1. Start your Flask application.
2. Open the application in your browser.
3. Navigate to the company search page.
4. Enter `Google`.
5. Click the Search button.
6. Check whether Google appears in the results.

**Expected output:** The application should display Google's company information.

##### Test different inputs

| Test input | Expected result |
| --- | --- |
| Google | Display Google |
| Microsoft | Display Microsoft |
| Infosys | Display Infosys |
| UnknownCompany | No results found |
| Empty input | Show validation message |
| google | Should work if search is case-insensitive |

##### Example Flask route

```python
@app.route('/search')
def search():
    query = request.args.get('q', '').strip()

    if not query:
        return render_template(
            'results.html',
            companies=[],
            message='Enter a company name'
        )

    conn = sqlite3.connect('companies.db')
    conn.row_factory = sqlite3.Row

    companies = conn.execute(
        "SELECT * FROM companies WHERE name LIKE ?",
        ('%' + query + '%',)
    ).fetchall()

    conn.close()

    return render_template(
        'results.html',
        companies=companies
    )
```

**Important:** Using `?` placeholders prevents SQL injection through search input.

### 3. How to test industry and location filters

Your application provides two important filtering options:

- Industry filter
- Location filter

These filters should display only companies matching the selected criteria.

##### Industry filter testing

Suppose the user selects:

`Technology`

Expected results:

- Google
- Microsoft

Companies belonging to IT Services should not appear.

##### Location filter testing

Suppose the user selects:

`Hyderabad`

Expected results:

- Google
- TCS

##### Combined filter testing

Suppose the user selects:

- Industry: Technology
- Location: Hyderabad

Expected result: Only companies matching both conditions should appear.

##### Example SQL query

```sql
SELECT *
FROM companies
WHERE industry = 'Technology'
AND location = 'Hyderabad';
```

##### Test cases

| Test case | Input | Expected result |
| --- | --- | --- |
| Industry filter | Technology | Technology companies |
| Location filter | Hyderabad | Hyderabad companies |
| Both filters | Technology + Hyderabad | Matching companies |
| No matching records | Unknown location | No results |
| Clear filters | All | Display all companies |

**Debugging tip:** If filters are not working, check whether the HTML form field names match the Flask route parameters and SQLite column names.

### 4. How to test the favorites feature

The favorites feature allows users to save companies for future reference.

##### Testing procedure

1. Open the company listing page.
2. Select Google.
3. Click the Add to Favorites button.
4. Navigate to the Favorites page.
5. Verify that Google appears.
6. Remove Google from favorites.
7. Verify that it disappears.

##### Expected database structure

Your favorites table could look like this:

```sql
CREATE TABLE favorites (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id INTEGER,
    FOREIGN KEY(company_id)
    REFERENCES companies(id)
);
```

##### Example insert operation

```python
conn.execute(
    "INSERT INTO favorites (company_id) VALUES (?)",
    (company_id,)
)

conn.commit()
```

##### Example retrieve operation

```python
favorites = conn.execute("""
    SELECT companies.*
    FROM companies
    JOIN favorites
    ON companies.id = favorites.company_id
""").fetchall()
```

##### Favorites test cases

| Test | Expected result |
| --- | --- |
| Add a company | Company saved |
| View favorites | Saved companies displayed |
| Remove favorite | Company removed |
| Add duplicate | Duplicate prevented if required |
| Invalid company ID | Error handled properly |

**Important:** If your application does not use authentication, clarify that favorites are shared or application-level favorites rather than individually associated with user accounts.

### 5. How to test company comparison

Your comparison feature allows users to compare two companies.

For example:

- Company 1: Google
- Company 2: Microsoft

The application should retrieve both company records and display their information side by side.

![Interactive card](assets/card-a9e96191-a3bc-468c-bde2-c62242c5e351-2.jpg)

> [!NOTE]
> **Card text**
>
> **Example comparison output**
>
> **Google**
>
> **Microsoft**
>
> | Attribute | Google | Microsoft |
> | --- | --- | --- |
> | Industry | Technology | Technology |
> | Location | Hyderabad | Bangalore |
> | Website | google.com | microsoft.com |

##### Testing procedure

1. Open the comparison page.
2. Select Google.
3. Select Microsoft.
4. Click Compare.
5. Verify that both company records appear.
6. Check whether the correct information is displayed.

##### Test cases

| Test case | Expected result |
| --- | --- |
| Select two companies | Display comparison |
| Select same company twice | Validation message |
| Select only one company | Validation message |
| Invalid company ID | Handle error |
| Select two valid companies | Display correct details |

##### Example Flask route

```python
@app.route('/compare', methods=['GET', 'POST'])
def compare():

    if request.method == 'POST':

        id1 = request.form.get('company1')
        id2 = request.form.get('company2')

        if not id1 or not id2:
            return "Select two companies"

        if id1 == id2:
            return "Select different companies"

        conn = sqlite3.connect('companies.db')
        conn.row_factory = sqlite3.Row

        companies = conn.execute(
            "SELECT * FROM companies WHERE id IN (?, ?)",
            (id1, id2)
        ).fetchall()

        conn.close()

        if len(companies) != 2:
            return "Invalid company selection"

        return render_template(
            'compare.html',
            companies=companies
        )

    return render_template('compare.html')
```

### 6. How to handle invalid inputs and errors

Input validation prevents incorrect data from entering your application.

For example, users might:

- Submit empty search fields.
- Enter invalid company IDs.
- Select the same company twice.
- Enter special characters.
- Submit incomplete forms.

##### Common validation examples

| Invalid input | Expected handling |
| --- | --- |
| Empty company name | Display required message |
| Invalid company ID | Display error |
| Same company comparison | Ask for different companies |
| Empty industry selection | Show all or ask user to select |
| Invalid location | Display no results |
| Database unavailable | Display friendly error |

##### Example validation in Flask

```python
@app.route('/add_company', methods=['POST'])
def add_company():

    name = request.form.get('name', '').strip()
    industry = request.form.get('industry', '').strip()
    location = request.form.get('location', '').strip()

    if not name:
        return "Company name is required"

    if not industry:
        return "Industry is required"

    if not location:
        return "Location is required"

    return "Input validation successful"
```

##### Handling database errors

```python
import sqlite3

try:
    conn = sqlite3.connect('companies.db')

    conn.execute(
        "SELECT * FROM companies"
    )

except sqlite3.Error as e:
    print("Database error:", e)

finally:
    if 'conn' in locals():
        conn.close()
```

For a real application, show users a friendly error message and log the technical error on the server instead of exposing database details.

### 7. How to test Flask routes and SQLite operations

This is particularly important because your project uses Flask as the backend and SQLite as the database.

#### A. Testing Flask routes

Flask provides a built-in test client.

You can test routes without manually opening the browser.

Create a file called `test_app.py`.

```python
import unittest
from app import app

class FlaskTestCase(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_home_page(self):
        response = self.client.get('/')

        self.assertEqual(
            response.status_code, 200
        )

    def test_search_page(self):
        response = self.client.get('/search?q=Google')

        self.assertEqual(
            response.status_code, 200
        )

if __name__ == '__main__':
    unittest.main()
```

Run the test:

```bash
python -m unittest test_app.py
```

Expected result:

```text
Ran 2 tests

OK
```

These tests assume your application has `/` and `/search` routes and that the search route returns a successful page.

#### B. Testing SQLite database operations

Open your Python terminal.

```python
import sqlite3

conn = sqlite3.connect('companies.db')

cursor = conn.cursor()

cursor.execute(
    "SELECT * FROM companies"
)

records = cursor.fetchall()

for record in records:
    print(record)

conn.close()
```

Check whether:

- Company records exist.
- Company IDs are unique.
- Industry and location values are correct.
- Favorites are stored correctly.
- Comparison retrieves the correct records.

You can also inspect your database using an SQLite database browser.

### 8. Common bugs and how to fix them

These are some common problems you may encounter during development.

| Bug | Possible reason | Solution |
| --- | --- | --- |
| Search returns nothing | Incorrect SQL query | Check query and column names |
| Filters don't work | Incorrect form field names | Match HTML and Flask names |
| Favorites not saving | Missing commit | Use `conn.commit()` |
| Favorites duplicated | No duplicate validation | Check before inserting |
| Comparison fails | Invalid company IDs | Validate both IDs |
| Page shows 404 | Incorrect route URL | Check Flask route |
| Template not found | Incorrect template location | Check `templates` folder |
| Database locked | Connection or transaction issue | Close connections and finish transactions |
| CSS not loading | Incorrect static path | Check `url_for('static', ...)` |
| Internal Server Error | Backend exception | Read Flask terminal traceback |

##### How to debug in VS Code

![如何透過 VSCode 的 Python Extension 進行 Debug ? Byte and Ink](assets/ui-a9e96191-a3bc-468c-bde2-c62242c5e351-3.jpg)

1. Open your project in VS Code.
2. Open `app.py`.
3. Click beside a line number to create a breakpoint.
4. Start debugging using F5.
5. Execute the feature in your browser.
6. Inspect variable values when execution pauses.
7. Identify the incorrect value or operation.
8. Correct the code and test again.

You should also check the browser's Developer Tools:

- Press F12.
- Open the Console tab to identify JavaScript errors.
- Open the Network tab to inspect requests and HTTP response codes.

### 9. Complete testing checklist for your project

Use this checklist before your final-year demonstration.

![Interactive card](assets/card-a9e96191-a3bc-468c-bde2-c62242c5e351-3.jpg)

> [!NOTE]
> **Card text**
>
> **Testing progress** · **0%**
>
> 0 of 16 tests completed
>
> **Basic**
>
> - [ ] Application starts successfully
>
> - [ ] Home page loads correctly
>
> **Search**
>
> - [ ] Company search returns correct results
>
> - [ ] Search handles empty inputs
>
> **Filters**
>
> - [ ] Industry filter works
>
> - [ ] Location filter works
>
> - [ ] Combined filters work
>
> **Favorites**
>
> - [ ] Add company to favorites
>
> - [ ] Display favorite companies
>
> - [ ] Remove favorite company
>
> **Comparison**
>
> - [ ] Compare two different companies
>
> - [ ] Prevent comparing the same company
>
> **Validation**
>
> - [ ] Invalid inputs are handled
>
> **Backend**
>
> - [ ] Flask routes return correct responses
>
> **Database**
>
> - [ ] SQLite insert and retrieve operations work
>
> **Debugging**
>
> - [ ] No unexpected errors in browser console
>
> Reset checklist

### 10. How to explain testing during your project demonstration

Here is a simple explanation you can speak to your project evaluator.

![Interactive card](assets/card-a9e96191-a3bc-468c-bde2-c62242c5e351-4.jpg)

> [!NOTE]
> **Card text**
>
> **Presentation script** · [Ready to speak]
>
> "After developing the Smart Company Discovery Platform, I performed testing and debugging to ensure that all the application features work correctly.
>
> First, I tested the company search functionality by entering different company names and verifying the results.
>
> Next, I tested the industry and location filters to ensure that the application displays companies based on the selected criteria.
>
> I also tested the favorites functionality by adding and removing companies and checking whether the changes were reflected in the SQLite database.
>
> For company comparison, I selected two different companies and verified whether their information was displayed correctly.
>
> I tested invalid inputs such as empty fields and incorrect company selections to ensure proper validation.
>
> Finally, I tested Flask routes and SQLite database operations and used VS Code debugging tools to identify and fix errors.
>
> Through these testing activities, I verified that the major functionalities of the application work as expected."
>
> Copy presentation script

---

#### My suggestion for your next development step

Bro, don't just explain testing theoretically. **Actually execute these test cases in your running application.** Your evaluator may ask you to demonstrate a search, add a favorite, compare two companies, or intentionally enter invalid information.

I can help you perform the testing practically, one feature at a time, using your actual Flask project files.
