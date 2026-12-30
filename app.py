from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3, os, json

app = Flask(__name__)
app.secret_key = "filesure-discovery-demo"
DB = os.path.join(os.path.dirname(__file__), "companies.db")

SEED = [{'name': 'TechNova Solutions', 'industry': 'Information Technology', 'city': 'Hyderabad', 'size': '201-500', 'website': 'https://example.com/technova', 'description': 'Software development, cloud services and enterprise automation.'}, {'name': 'GreenLeaf Healthcare', 'industry': 'Healthcare', 'city': 'Chennai', 'size': '51-200', 'website': 'https://example.com/greenleaf', 'description': 'Digital health services and healthcare technology solutions.'}, {'name': 'FinEdge Analytics', 'industry': 'Finance', 'city': 'Bengaluru', 'size': '51-200', 'website': 'https://example.com/finedge', 'description': 'Financial analytics, risk insights and business intelligence.'}, {'name': 'BrightPath Education', 'industry': 'Education', 'city': 'Vijayawada', 'size': '11-50', 'website': 'https://example.com/brightpath', 'description': 'Learning platforms and education technology services.'}, {'name': 'SkyRoute Logistics', 'industry': 'Logistics', 'city': 'Mumbai', 'size': '201-500', 'website': 'https://example.com/skyroute', 'description': 'Supply-chain, delivery and logistics management services.'}, {'name': 'PixelCraft Digital', 'industry': 'Marketing', 'city': 'Hyderabad', 'size': '11-50', 'website': 'https://example.com/pixelcraft', 'description': 'Digital marketing, branding and creative technology.'}, {'name': 'AgriNext Innovations', 'industry': 'Agriculture', 'city': 'Pune', 'size': '51-200', 'website': 'https://example.com/agrinext', 'description': 'Agricultural technology and farm productivity solutions.'}, {'name': 'SecureStack Systems', 'industry': 'Cybersecurity', 'city': 'Bengaluru', 'size': '201-500', 'website': 'https://example.com/securestack', 'description': 'Cybersecurity assessments and secure infrastructure services.'}, {'name': 'UrbanNest Realty', 'industry': 'Real Estate', 'city': 'Delhi', 'size': '51-200', 'website': 'https://example.com/urbannest', 'description': 'Property discovery and real-estate advisory services.'}, {'name': 'AquaPure Technologies', 'industry': 'Environment', 'city': 'Visakhapatnam', 'size': '11-50', 'website': 'https://example.com/aquapure', 'description': 'Water monitoring and environmental technology solutions.'}, {'name': 'CloudBridge Networks', 'industry': 'Information Technology', 'city': 'Pune', 'size': '501-1000', 'website': 'https://example.com/cloudbridge', 'description': 'Cloud migration, managed IT and network services.'}, {'name': 'MediTrack Labs', 'industry': 'Healthcare', 'city': 'Bengaluru', 'size': '11-50', 'website': 'https://example.com/meditrack', 'description': 'Healthcare software and laboratory workflow tools.'}]

def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS companies(
            id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT UNIQUE, industry TEXT,
            city TEXT, size TEXT, website TEXT, description TEXT)""")
        con.execute("""CREATE TABLE IF NOT EXISTS favorites(
            id INTEGER PRIMARY KEY AUTOINCREMENT, company_id INTEGER UNIQUE,
            FOREIGN KEY(company_id) REFERENCES companies(id))""")
        con.execute("""CREATE TABLE IF NOT EXISTS searches(
            id INTEGER PRIMARY KEY AUTOINCREMENT, term TEXT, searched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
        if con.execute("SELECT COUNT(*) FROM companies").fetchone()[0] == 0:
            con.executemany("INSERT INTO companies(name,industry,city,size,website,description) VALUES(:name,:industry,:city,:size,:website,:description)", SEED)

@app.route("/")
def index():
    q = request.args.get("q","").strip()
    industry = request.args.get("industry","")
    city = request.args.get("city","")
    sql = "SELECT * FROM companies WHERE 1=1"
    args = []
    if q:
        sql += " AND (name LIKE ? OR description LIKE ?)"
        args += [f"%{q}%",f"%{q}%"]
    if industry:
        sql += " AND industry=?"; args.append(industry)
    if city:
        sql += " AND city=?"; args.append(city)
    sql += " ORDER BY name"
    with connect() as con:
        companies = con.execute(sql,args).fetchall()
        industries = [r[0] for r in con.execute("SELECT DISTINCT industry FROM companies ORDER BY industry")]
        cities = [r[0] for r in con.execute("SELECT DISTINCT city FROM companies ORDER BY city")]
        favorites = {r[0] for r in con.execute("SELECT company_id FROM favorites")}
        total = con.execute("SELECT COUNT(*) FROM companies").fetchone()[0]
        fav_count = len(favorites)
        if q:
            con.execute("INSERT INTO searches(term) VALUES(?)",(q,))
        recent = con.execute("SELECT term FROM searches ORDER BY id DESC LIMIT 5").fetchall()
    # Simple explainable recommendation: rank companies matching selected industry/city.
    recommendations = []
    if industry or city:
        with connect() as con:
            recommendations = con.execute(
                "SELECT * FROM companies WHERE (?='' OR industry=?) AND (?='' OR city=?) ORDER BY name LIMIT 3",
                (industry,industry,city,city)).fetchall()
    return render_template("index.html", companies=companies, q=q, industry=industry, city=city,
        industries=industries, cities=cities, favorites=favorites, total=total,
        fav_count=fav_count, recommendations=recommendations, recent=recent)

@app.post("/favorite/<int:company_id>")
def favorite(company_id):
    with connect() as con:
        exists = con.execute("SELECT 1 FROM favorites WHERE company_id=?",(company_id,)).fetchone()
        if exists:
            con.execute("DELETE FROM favorites WHERE company_id=?",(company_id,))
            flash("Removed from favourites.")
        else:
            con.execute("INSERT OR IGNORE INTO favorites(company_id) VALUES(?)",(company_id,))
            flash("Added to favourites.")
    return redirect(request.referrer or url_for("index"))

@app.route("/company/<int:company_id>")
def detail(company_id):
    with connect() as con:
        company = con.execute("SELECT * FROM companies WHERE id=?",(company_id,)).fetchone()
    if not company: return "Company not found",404
    return render_template("detail.html",company=company)

@app.route("/favorites")
def favorites():
    with connect() as con:
        rows = con.execute("SELECT c.* FROM companies c JOIN favorites f ON c.id=f.company_id ORDER BY c.name").fetchall()
    return render_template("favorites.html",companies=rows)
@app.route("/compare", methods=["GET", "POST"])
def compare():

    with connect() as con:
        companies = con.execute(
            "SELECT * FROM companies ORDER BY name"
        ).fetchall()

        company1 = None
        company2 = None

        if request.method == "POST":

            id1 = request.form.get("company1")
            id2 = request.form.get("company2")

            if id1 == id2:
                flash("Please select two different companies.")
            else:
                company1 = con.execute(
                    "SELECT * FROM companies WHERE id=?", (id1,)
                ).fetchone()

                company2 = con.execute(
                    "SELECT * FROM companies WHERE id=?", (id2,)
                ).fetchone()

    return render_template(
        "compare.html",
        companies=companies,
        company1=company1,
        company2=company2
    )
init_db()

if __name__ == "__main__":
    app.run(debug=False)
