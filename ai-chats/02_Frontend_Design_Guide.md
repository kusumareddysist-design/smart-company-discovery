---
title: "Frontend Design Guide"
source: "https://chatgpt.com/c/6b354e51-ba78-83ec-81de-090fa1f11cc0"
created: 2026-12-30T18:32:50.203Z
model: "gpt-6"
format: Markdown
tags:
  - chatgpt
---

# Frontend Design Guide

## You

I am developing a Smart Company Discovery Platform using Python Flask, HTML, CSS, and JavaScript.



The application includes company search, industry and location filters, company profile pages, favorites, and company comparison.



Explain how to design the frontend for this project.



Cover:

1. HTML page structure.
2. CSS styling and responsive layouts.
3. JavaScript interactions.
4. Flask Jinja templates.
5. How frontend forms send data to Flask routes.
6. How company information is displayed dynamically.

Use practical examples and beginner-friendly explanations suitable for a final-year engineering project.

---

## ChatGPT

Bro, let's design the frontend of your **Smart Company Discovery Platform** step by step. Since you're using Python Flask, HTML, CSS, JavaScript, and SQLite, we'll focus on building a clean, professional frontend suitable for your final-year engineering project and project demonstration.

### 1. Frontend architecture

The frontend is the part of the application that users interact with.

Your application should follow this structure:

![Interactive card](assets/card-0a765eb3-c9b8-4675-90a5-81dc3efc0c5a-1.jpg)

> [!NOTE]
> **Card text**
>
> **Smart Company Discovery Platform**
>
> User Interface
>
> **HTML**
>
> Page structure
>
> **CSS**
>
> Appearance
>
> **JavaScript**
>
> Interactions
>
> **Flask + Jinja2**
>
> Routes, templates and dynamic data
>
> **SQLite Database**
>
> Companies and favourite records

Each technology has a separate responsibility:

- HTML creates the page structure.
- CSS controls colours, spacing, layouts and responsiveness.
- JavaScript handles user interactions.
- Flask processes requests and sends data to templates.
- Jinja2 displays dynamic information.
- SQLite stores company and favourite information.

### 2. HTML page structure

HTML defines the structure of every page in your application.

You should create separate pages for different functionalities.

#### Recommended frontend pages

| | |
| --- | --- |
| [![Codesis Technologies   AI Solutions & Intelligent Systems](assets/card-0a765eb3-c9b8-4675-90a5-81dc3efc0c5a-2-pic1.jpg)](assets/ui-0a765eb3-c9b8-4675-90a5-81dc3efc0c5a-1.jpg) | **1. Home / Dashboard**<br>Displays the platform introduction, search bar, popular industries and company statistics. |
| [![Jobster](assets/card-0a765eb3-c9b8-4675-90a5-81dc3efc0c5a-2-pic2.jpg)](assets/ui-0a765eb3-c9b8-4675-90a5-81dc3efc0c5a-2.jpg) | **2. Company Search**<br>Displays company search results with industry and location filters. |
| [![Features - Firmium](assets/card-0a765eb3-c9b8-4675-90a5-81dc3efc0c5a-2-pic3.jpg)](assets/ui-0a765eb3-c9b8-4675-90a5-81dc3efc0c5a-3.jpg) | **3. Company Details**<br>Displays the selected company's name, industry, location and description. |
| [![Vizologi Software Reviews, Demo & Pricing - 2026](assets/card-0a765eb3-c9b8-4675-90a5-81dc3efc0c5a-2-pic4.jpg)](assets/ui-0a765eb3-c9b8-4675-90a5-81dc3efc0c5a-4.jpg) | **4. Favourite Companies**<br>Displays companies saved by the user. |
| [![M&A & Investment Intelligence for Emerging Markets   EMIS](assets/card-0a765eb3-c9b8-4675-90a5-81dc3efc0c5a-2-pic5.jpg)](assets/ui-0a765eb3-c9b8-4675-90a5-81dc3efc0c5a-5.jpg) | **5. Company Comparison**<br>Displays two selected companies side by side. |

#### Example HTML structure

Create a file called `index.html`.

```html
<!DOCTYPE html>
<html>
<head>
    <title>Smart Company Discovery</title>
    <link rel="stylesheet"
          href="{{ url_for('static',
          filename='css/style.css') }}">
</head>

<body>

    <header>
        <h1>Smart Company Discovery</h1>

        <nav>
            <a href="/">Home</a>
            <a href="/companies">Companies</a>
            <a href="/favorites">Favorites</a>
            <a href="/compare">Compare</a>
        </nav>
    </header>

    <main>
        <h2>Discover Companies</h2>

        <form action="/companies" method="GET">

            <input type="text"
                   name="search"
                   placeholder="Search companies">

            <button type="submit">Search</button>

        </form>
    </main>

</body>
</html>
```

**Explanation:**

- `header` contains the application name and navigation.
- `nav` provides links to different pages.
- `main` contains the primary page content.
- `form` collects the company search input.
- `button` submits the search request.

### 3. CSS styling and responsive layouts

CSS makes your application attractive and professional.

For your project, use a modern business dashboard design.

#### Suggested design

![Search images (3)](assets/strip-0a765eb3-c9b8-4675-90a5-81dc3efc0c5a-1.jpg)

Recommended design choices:

| Element | Suggested styling |
| --- | --- |
| Background | Light grey or white |
| Primary colour | Dark blue |
| Buttons | Blue with rounded corners |
| Company cards | White with subtle shadows |
| Font | Arial or Inter |
| Navigation | Dark blue or white |
| Layout | Responsive grid |

#### Example CSS

Create `static/css/style.css`.

```css
body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #f4f6f9;
    color: #333;
}

header {
    background: #173b65;
    color: white;
    padding: 20px;
}

nav a {
    color: white;
    text-decoration: none;
    margin-right: 20px;
}

main {
    padding: 30px;
}

input, select {
    padding: 12px;
    border: 1px solid #ccc;
    border-radius: 6px;
}

button {
    background: #1769aa;
    color: white;
    padding: 12px 20px;
    border: none;
    border-radius: 6px;
    cursor: pointer;
}

.company-card {
    background: white;
    padding: 20px;
    margin: 15px 0;
    border-radius: 10px;
    box-shadow: 0 2px 8px #ddd;
}

.company-grid {
    display: grid;
    grid-template-columns:
        repeat(auto-fit, minmax(250px, 1fr));
    gap: 20px;
}
```

#### Responsive design

Responsive design means your website adjusts to different screen sizes.

For example:

- Desktop: three company cards per row.
- Tablet: two company cards per row.
- Mobile: one company card per row.

The `auto-fit` and `minmax()` properties help achieve this automatically.

### 4. JavaScript interactions

JavaScript makes the frontend interactive without requiring a full page reload for every action.

Your application can use JavaScript for:

1. Search input validation.
2. Filtering companies.
3. Adding companies to favourites.
4. Selecting companies for comparison.
5. Displaying confirmation messages.

#### Example: Search validation

Create `static/js/script.js`.

```javascript
function validateSearch() {

    let search = document
        .getElementById("searchBox").value;

    if (search.trim() === "") {

        alert("Please enter a company name");
        return false;
    }

    return true;
}
```

Connect it to your HTML:

```html
<form action="/companies"
      method="GET"
      onsubmit="return validateSearch()">

    <input type="text"
           id="searchBox"
           name="search"
           placeholder="Enter company name">

    <button type="submit">Search</button>

</form>

<script src="{{ url_for('static',
filename='js/script.js') }}"></script>
```

**How it works:**

1. User enters a company name.
2. JavaScript checks whether the input is empty.
3. If empty, an alert is displayed.
4. Otherwise, the form is submitted to Flask.

#### Example: Add to favourites

```javascript
function addFavorite(companyId) {

    fetch(`/add_favorite/${companyId}`, {
        method: "POST"
    })
    .then(response => response.json())
    .then(data => {
        alert(data.message);
    });
}
```

This sends a POST request to Flask without reloading the entire page.

### 5. Flask Jinja templates

Jinja2 is the template engine used by Flask.

It allows you to display Python data dynamically inside HTML.

Instead of writing company information manually, Flask sends information to the HTML template.

#### Recommended folder structure

Organise your project like this:

```text
SmartCompanyDiscovery/
│
├── app.py
│
├── database.db
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── companies.html
│   ├── company_details.html
│   ├── favorites.html
│   └── compare.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    ├── js/
    │   └── script.js
    │
    └── images/
```

#### What is base.html?

`base.html` contains common elements such as:

- Navigation bar.
- Application title.
- Footer.
- CSS and JavaScript references.

Other pages can reuse this structure through template inheritance.

Example:

**base.html**

```html
<!DOCTYPE html>
<html>
<head>
    <title>Smart Company Discovery</title>

    <link rel="stylesheet"
          href="{{ url_for('static',
          filename='css/style.css') }}">
</head>

<body>

    <header>
        <h1>Smart Company Discovery</h1>

        <nav>
            <a href="/">Home</a>
            <a href="/companies">Companies</a>
            <a href="/favorites">Favorites</a>
        </nav>
    </header>

    {% block content %}
    {% endblock %}

</body>
</html>
```

**companies.html**

```html
{% extends "base.html" %}

{% block content %}

<h2>Available Companies</h2>

{% for company in companies %}

    <div class="company-card">

        <h3>{{ company.name }}</h3>

        <p>{{ company.industry }}</p>

        <p>{{ company.location }}</p>

        <a href="/company/{{ company.id }}">
            View Details
        </a>

    </div>

{% endfor %}

{% endblock %}
```

Important Jinja syntax:

| Syntax | Purpose |
| --- | --- |
| `{{ company.name }}` | Displays a variable |
| `{% for %}` | Starts a loop |
| `{% if %}` | Checks a condition |
| `{% endif %}` | Ends a condition |
| `{% endfor %}` | Ends a loop |
| `{% extends %}` | Inherits another template |

### 6. How frontend forms send data to Flask routes

This is one of the most important concepts in your project.

The frontend collects information, and Flask receives and processes it.

There are two common HTTP methods.

#### GET request

Used for searching and filtering companies.

HTML:

```html
<form action="/companies" method="GET">

    <input type="text"
           name="search"
           placeholder="Company name">

    <select name="industry">
        <option value="">All Industries</option>
        <option value="IT">IT</option>
        <option value="Finance">Finance</option>
    </select>

    <button type="submit">Search</button>

</form>
```

Flask:

```python
@app.route('/companies')
def companies():

    search = request.args.get('search', '')
    industry = request.args.get('industry', '')

    # Retrieve matching companies from SQLite

    return render_template(
        'companies.html',
        companies=companies
    )
```

Here, `request.args.get()` retrieves the values sent through the GET request.

#### POST request

Used for operations such as adding a company to favourites.

HTML:

```html
<form action="/add_favorite/1"
      method="POST">

    <button type="submit">
        Add to Favorites
    </button>

</form>
```

Flask:

```python
@app.route('/add_favorite/<int:company_id>',
           methods=['POST'])
def add_favorite(company_id):

    # Save company_id in favorites table

    return redirect('/favorites')
```

The POST method is suitable because the application is modifying stored information.

### 7. How company information is displayed dynamically

This is where the frontend and backend work together.

Imagine your SQLite database contains the following records:

| ID | Company | Industry | Location |
| ---: | --- | --- | --- |
| 1 | Infosys | IT | Bengaluru |
| 2 | TCS | IT | Mumbai |
| 3 | HDFC Bank | Finance | Mumbai |

When a user visits the company page:

**Step 1:** Flask retrieves company records from SQLite.

```python
@app.route('/companies')
def companies():

    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row

    companies = conn.execute(
        "SELECT * FROM companies"
    ).fetchall()

    conn.close()

    return render_template(
        'companies.html',
        companies=companies
    )
```

**Step 2:** Flask passes the records to `companies.html`.

**Step 3:** Jinja loops through the records and displays them.

```html
{% for company in companies %}

<div class="company-card">

    <h3>{{ company['name'] }}</h3>

    <p>Industry:
        {{ company['industry'] }}
    </p>

    <p>Location:
        {{ company['location'] }}
    </p>

    <a href="/company/{{ company['id'] }}">
        View Company
    </a>

</div>

{% endfor %}
```

**Step 4:** The user sees dynamically generated company cards.

![VentroX](assets/ui-0a765eb3-c9b8-4675-90a5-81dc3efc0c5a-7.jpg)

This means you don't need to manually create an HTML card for every company. The template generates cards automatically from database records.

---

### 8. Complete frontend-to-backend workflow

Understand this workflow carefully because it is important for your project explanation and viva.

![Interactive card](assets/card-0a765eb3-c9b8-4675-90a5-81dc3efc0c5a-3.jpg)

> [!NOTE]
> **Card text**
>
> 1. **User interacts with frontend**
>    User enters a company name or selects an industry.
> 2. **HTML form collects information**
>    Search input and filters collect user selections.
> 3. **JavaScript validates input**
>    Checks empty values and handles interactive actions.
> 4. **Flask receives the request**
>    GET or POST route processes the submitted information.
> 5. **SQLite retrieves or updates data**
>    Flask executes the required SQL query.
> 6. **Jinja renders the HTML**
>    Python data is inserted into the appropriate template.
> 7. **Results appear on the screen**
>    User sees company cards, details, favourites or comparison results.

### 9. Implementation order for your project

I recommend developing the frontend in this order:

| Step | Task | Expected result |
| --- | --- | --- |
| 1 | Create base.html | Common navigation |
| 2 | Create index.html | Dashboard |
| 3 | Create companies.html | Company search page |
| 4 | Add CSS | Professional styling |
| 5 | Add JavaScript | Input validation |
| 6 | Connect Flask routes | Search and filtering |
| 7 | Create company details page | Dynamic company profiles |
| 8 | Create favorites page | Saved companies |
| 9 | Create comparison page | Side-by-side comparison |
| 10 | Test responsiveness | Mobile and desktop layouts |

### 10. What you should understand for your project viva

Be prepared to explain these questions:

1. What is the difference between HTML, CSS and JavaScript?
2. What is the purpose of Jinja2 in Flask?
3. What is the difference between GET and POST?
4. How does Flask send database records to HTML?
5. What is template inheritance?
6. How does JavaScript communicate with Flask?
7. What is responsive web design?
8. How are company records dynamically displayed?

**My recommendation:** Complete the frontend using reusable templates rather than creating every page independently. This makes your application easier to maintain and gives it a consistent professional appearance.

---

#### Let's start building the actual frontend

Since you're developing this as a final-year project, let's implement one page at a time and test each page before moving forward.

**First task: Create `base.html` with the navigation bar and common page layout.**

Once that is working, we'll build the dashboard, company search page, filters, company cards, and remaining modules step by step.


## Non-text content not included

- 0a765eb3-c9b8-4675-90a5-81dc3efc0c5a: Galleries hold the 3 pictures ChatGPT shows first; 12 more are not included (setting “Galleries”)
