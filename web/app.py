from flask import Flask, render_template_string, request, redirect
import oracledb

app = Flask(__name__)

def get_db_connection():
    return oracledb.connect(
        user="petstore",
        password="petstore123",
        dsn="localhost:1521/FREEPDB1"  # Match your SQL Developer Service Name/SID
    )

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>PetStore Central DBMS - Pet Inventory</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background: #f4f6f9; }
        table { width: 100%; border-collapse: collapse; background: #fff; margin-top: 20px; }
        th, td { padding: 10px; border: 1px solid #ddd; text-align: left; }
        th { background: #1e293b; color: #fff; }
        .card { background: #fff; padding: 15px; border-radius: 6px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }
    </style>
</head>
<body>
    <h2>Pet Inventory & Care Management</h2>
    <div class="card">
        <h3>Add New Pet</h3>
        <form method="POST" action="/add_pet">
            <input type="text" name="pet_id" placeholder="Pet ID (e.g. PET011)" required>
            <input type="text" name="pet_name" placeholder="Name" required>
            <input type="text" name="pet_type" placeholder="Breed/Type" required>
            <input type="number" step="0.01" name="pet_price" placeholder="Price (RM)" required>
            <input type="date" name="birthdate" required>
            <select name="sex"><option value="Male">Male</option><option value="Female">Female</option></select>
            <input type="number" step="0.01" name="weight" placeholder="Weight (kg)" required>
            <input type="text" name="location" placeholder="Birth Location">
            <select name="vaccinated"><option value="Yes">Vaccinated: Yes</option><option value="No">Vaccinated: No</option></select>
            <select name="store_id">
                <option value="STR01">STR01 - Shah Alam HQ</option>
                <option value="STR02">STR02 - Subang Jaya</option>
                <option value="STR03">STR03 - Bangsar</option>
                <option value="STR04">STR04 - Johor Bahru</option>
            </select>
            <button type="submit">Add Pet</button>
        </form>
    </div>

    <table>
        <tr>
            <th>Pet ID</th><th>Name</th><th>Type</th><th>Price (RM)</th><th>Sex</th><th>Weight</th><th>Vaccinated</th><th>Branch</th>
        </tr>
        {% for pet in pets %}
        <tr>
            <td>{{ pet[0] }}</td><td>{{ pet[1] }}</td><td>{{ pet[2] }}</td>
            <td>{{ "%.2f"|format(pet[3]) }}</td><td>{{ pet[4] }}</td>
            <td>{{ pet[5] }} kg</td><td>{{ pet[6] }}</td><td>{{ pet[7] }}</td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
"""

@app.route("/")
def index():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT p.PET_ID, p.PET_NAME, p.PET_TYPE, p.PET_PRICE, p.PET_SEX, p.PET_WEIGHT, p.PET_VACCINATEDSTATUS, b.STORE_NAME
        FROM PET p JOIN BRANCH_STORE b ON p.STORE_ID = b.STORE_ID ORDER BY p.PET_ID
    """)
    pets = cur.fetchall()
    cur.close()
    conn.close()
    return render_template_string(HTML_TEMPLATE, pets=pets)

@app.route("/add_pet", methods=["POST"])
def add_pet():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO PET (PET_ID, PET_NAME, PET_TYPE, PET_PRICE, PET_BIRTHDATE, PET_SEX, PET_WEIGHT, PET_BIRTHLOCATION, PET_VACCINATEDSTATUS, STORE_ID)
        VALUES (:1, :2, :3, :4, TO_DATE(:5, 'YYYY-MM-DD'), :6, :7, :8, :9, :10)
    """, (
        request.form["pet_id"], request.form["pet_name"], request.form["pet_type"],
        float(request.form["pet_price"]), request.form["birthdate"], request.form["sex"],
        float(request.form["weight"]), request.form["location"], request.form["vaccinated"],
        request.form["store_id"]
    ))
    conn.commit()
    cur.close()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)