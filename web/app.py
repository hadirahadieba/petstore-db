from flask import Flask, render_template, request, redirect, url_for, flash
import oracledb

app = Flask(__name__)
app.secret_key = "petstore_secret_key"

def get_db_connection():
    return oracledb.connect(
        user="petstore",
        password="petstore123",
        dsn="localhost:1521/FREEPDB1"
    )

# ==========================================
# ROUTE 1: PET INVENTORY (READ + CREATE)
# ==========================================
@app.route("/")
@app.route("/pets")
def pets():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT p.PET_ID, p.PET_NAME, p.PET_TYPE, p.PET_PRICE,
               TO_CHAR(p.PET_BIRTHDATE, 'YYYY-MM-DD'), p.PET_SEX,
               p.PET_WEIGHT, p.PET_BIRTHLOCATION, p.PET_VACCINATEDSTATUS,
               p.STORE_ID, b.STORE_NAME
        FROM PET p
        JOIN BRANCH_STORE b ON p.STORE_ID = b.STORE_ID
        ORDER BY p.PET_ID
    """)
    pet_list = cur.fetchall()

    cur.execute("SELECT STORE_ID, STORE_NAME FROM BRANCH_STORE ORDER BY STORE_ID")
    branches = cur.fetchall()

    cur.close()
    conn.close()
    return render_template("pets.html", pets=pet_list, branches=branches)

@app.route("/add_pet", methods=["POST"])
def add_pet():
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            INSERT INTO PET (
                PET_ID, PET_NAME, PET_TYPE, PET_PRICE, PET_BIRTHDATE,
                PET_SEX, PET_WEIGHT, PET_BIRTHLOCATION, PET_VACCINATEDSTATUS, STORE_ID
            ) VALUES (
                :1, :2, :3, :4, TO_DATE(:5, 'YYYY-MM-DD'),
                :6, :7, :8, :9, :10
            )
        """, (
            request.form["pet_id"].strip(),
            request.form["pet_name"].strip(),
            request.form["pet_type"].strip(),
            float(request.form["pet_price"]),
            request.form["birthdate"],
            request.form["sex"],
            float(request.form["weight"]),
            request.form["location"].strip(),
            request.form["vaccinated"],
            request.form["store_id"]
        ))
        conn.commit()
        flash("Pet added successfully!", "success")
    except Exception as e:
        conn.rollback()
        flash(f"Error adding pet: {e}", "error")
    finally:
        cur.close()
        conn.close()
    return redirect(url_for("pets"))

# ==========================================
# ROUTE 2: PET INVENTORY (UPDATE + DELETE)
# ==========================================
@app.route("/update_pet/<pet_id>", methods=["POST"])
def update_pet(pet_id):
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            UPDATE PET
            SET PET_PRICE = :1,
                PET_WEIGHT = :2,
                PET_VACCINATEDSTATUS = :3,
                STORE_ID = :4
            WHERE PET_ID = :5
        """, (
            float(request.form["pet_price"]),
            float(request.form["weight"]),
            request.form["vaccinated"],
            request.form["store_id"],
            pet_id
        ))
        conn.commit()
        flash(f"Updated {pet_id} successfully!", "success")
    except Exception as e:
        conn.rollback()
        flash(f"Error updating pet: {e}", "error")
    finally:
        cur.close()
        conn.close()
    return redirect(url_for("pets"))

@app.route("/delete_pet/<pet_id>", methods=["POST"])
def delete_pet(pet_id):
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM PET WHERE PET_ID = :1", (pet_id,))
        conn.commit()
        flash(f"Deleted {pet_id}.", "success")
    except Exception as e:
        conn.rollback()
        flash(f"Cannot delete {pet_id} (check linked sales/medical records): {e}", "error")
    finally:
        cur.close()
        conn.close()
    return redirect(url_for("pets"))

# ==========================================
# ROUTE 3: SQL ANALYTICAL REPORTS (5 QUERIES)
# ==========================================
@app.route("/reports")
def reports():
    conn = get_db_connection()
    cur = conn.cursor()

    # Query 1: Branch Inventory Summary (GROUP BY + COUNT + AVG)
    cur.execute("""
        SELECT b.STORE_ID, b.STORE_NAME, b.STORE_LOCATION,
               COUNT(p.PET_ID) AS TOTAL_PETS,
               NVL(ROUND(AVG(p.PET_PRICE), 2), 0) AS AVG_PRICE
        FROM BRANCH_STORE b
        LEFT JOIN PET p ON b.STORE_ID = p.STORE_ID
        GROUP BY b.STORE_ID, b.STORE_NAME, b.STORE_LOCATION
        ORDER BY TOTAL_PETS DESC
    """)
    q1_branch_inventory = cur.fetchall()

    # Query 2: Vaccination Compliance Breakdown
    cur.execute("""
        SELECT PET_VACCINATEDSTATUS, COUNT(*) AS PET_COUNT,
               ROUND(SUM(PET_PRICE), 2) AS TOTAL_VALUE
        FROM PET
        GROUP BY PET_VACCINATEDSTATUS
    """)
    q2_vaccination = cur.fetchall()

    # Query 3: Total Sales Revenue per Branch (Multi-table JOIN)
    cur.execute("""
        SELECT b.STORE_NAME, COUNT(DISTINCT s.SALES_ID) AS TRANSACTIONS,
               NVL(SUM(sd.SUBTOTAL), 0) AS TOTAL_REVENUE
        FROM BRANCH_STORE b
        LEFT JOIN EMPLOYEES e ON b.STORE_ID = e.STORE_ID
        LEFT JOIN SALES s ON e.EMP_ID = s.EMP_ID
        LEFT JOIN SALES_DETAIL sd ON s.SALES_ID = sd.SALES_ID
        GROUP BY b.STORE_NAME
        ORDER BY TOTAL_REVENUE DESC
    """)
    q3_sales_revenue = cur.fetchall()

    # Query 4: Service Booking Summary by Service Type
    cur.execute("""
        SELECT sv.SERVICE_NAME, sv.SERVICE_PRICE,
               COUNT(sb.BOOKING_ID) AS TOTAL_BOOKINGS
        FROM SERVICE sv
        LEFT JOIN SERVICE_BOOKING sb ON sv.SERVICE_ID = sb.SERVICE_ID
        GROUP BY sv.SERVICE_NAME, sv.SERVICE_PRICE
        ORDER BY TOTAL_BOOKINGS DESC
    """)
    q4_service_bookings = cur.fetchall()

    # Query 5: High-Value Pets Above Average Price (Subquery)
    cur.execute("""
        SELECT PET_ID, PET_NAME, PET_TYPE, PET_PRICE
        FROM PET
        WHERE PET_PRICE > (SELECT AVG(PET_PRICE) FROM PET)
        ORDER BY PET_PRICE DESC
    """)
    q5_premium_pets = cur.fetchall()

    cur.close()
    conn.close()
    return render_template(
        "reports.html",
        q1=q1_branch_inventory,
        q2=q2_vaccination,
        q3=q3_sales_revenue,
        q4=q4_service_bookings,
        q5=q5_premium_pets
    )

if __name__ == "__main__":
    app.run(debug=True)