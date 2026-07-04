import os
from flask import Flask, request , jsonify , render_template
import mysql.connector


app = Flask(__name__)

# ── DATABASE CONNECTION ──
db = mysql.connector.connect(
    host     = os.environ.get('DB_HOST', 'localhost'),
    port     = int(os.environ.get('DB_PORT', 3306)),
    user     = os.environ.get('DB_USER', 'root'),
    password = os.environ.get('DB_PASS', 'kiran'),
    database = os.environ.get('DB_NAME', 'apnacare_db')
)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return render_template('register.html')
    try:
        data = request.json
        cursor = db.cursor()
        cursor.execute("""
            INSERT INTO users (name, email, password, role, phone)
            VALUES (%s, %s, %s, %s, %s)
        """, (data['name'], data['email'], data['password'],
              data['role'], data['phone']))
        db.commit()
        return jsonify({"message": "Registered successfully!"})
    except Exception as e:
        return jsonify({"message": str(e)}), 500
    
    
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    data = request.json
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT * FROM users 
        WHERE email=%s AND password=%s
    """, (data['email'], data['password']))
    user = cursor.fetchone()
    if user:
        return jsonify({
            "success": True,
            "role": user['role'],
            "name": user['name'],
            "id": user['id']
        })
    return jsonify({"success": False,
                    "message": "Invalid email or password!"})


@app.route('/parent')
def parent_home():
    return render_template('parent_home.html')

@app.route('/checkin', methods=['POST'])
def checkin():
    data = request.json
    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO health_checkin 
        (parent_id, feeling, bp_systolic, bp_diastolic, 
         sugar_level, notes, checkin_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (data['parent_id'], data['feeling'], 
          data['bp_systolic'], data['bp_diastolic'],
          data['sugar_level'], data['notes'],
          __import__('datetime').date.today()))
    db.commit()
    return jsonify({"message": "Saved!"})

@app.route('/sos', methods=['POST'])
def sos():
    data = request.json
    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO alerts 
        (parent_id, child_id, alert_type, message)
        VALUES (%s, %s, 'sos', 
        ' EMERGENCY! Parent needs help immediately!')
    """, (data['parent_id'], data['child_id']))
    db.commit()
    return jsonify({"message": "SOS sent!"})
@app.route('/dashboard')
def dashboard():
    return render_template('child_dashboard.html')

@app.route('/dashboard-data/<int:child_id>')
def dashboard_data(child_id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT * FROM health_checkin
        ORDER BY created_at DESC LIMIT 7
    """)
    health = cursor.fetchall()
    
    for h in health:
        if h.get('checkin_date'):
            h['checkin_date'] = str(h['checkin_date'])
        if h.get('created_at'):
            h['created_at'] = str(h['created_at'])
    
    cursor.execute("""
        SELECT * FROM alerts
        WHERE is_read = FALSE
        ORDER BY created_at DESC
        LIMIT 5
    """)
    alerts = cursor.fetchall()
    
    for a in alerts:
        if a.get('created_at'):
            a['created_at'] = str(a['created_at'])
    
    return jsonify({"health": health, "alerts": alerts})


@app.route('/medicines')
def medicines():
    return render_template('medicines.html')

@app.route('/add-medicine', methods=['POST'])
def add_medicine():
    data = request.json
    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO medicines 
        (parent_id, medicine_name, time_to_take, date)
        VALUES (%s, %s, %s, %s)
    """, (data['parent_id'], data['medicine_name'],
          data['time_to_take'],
          __import__('datetime').date.today()))
    db.commit()
    return jsonify({"message": "Medicine added!"})

@app.route('/get-medicines/<int:parent_id>')
def get_medicines(parent_id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT * FROM medicines 
        WHERE parent_id = %s AND date = %s
    """, (parent_id, __import__('datetime').date.today()))
    medicines = cursor.fetchall()
    return jsonify({"medicines": medicines})

@app.route('/medicine-taken', methods=['POST'])
def medicine_taken():
    data = request.json
    cursor = db.cursor()
    cursor.execute("""
        UPDATE medicines SET taken = TRUE 
        WHERE id = %s
    """, (data['medicine_id'],))
    db.commit()
    return jsonify({"message": "Marked as taken!"})

@app.route('/update-location', methods=['POST'])
def update_location():
    data = request.json
    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO location_log (parent_id, status)
        VALUES (%s, %s)
    """, (data['parent_id'], data['status']))
    db.commit()
    return jsonify({"message": "Location updated!"})

@app.route('/get-location/<int:parent_id>')
def get_location(parent_id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT * FROM location_log
        WHERE parent_id = %s
        ORDER BY updated_at DESC LIMIT 1
    """, (parent_id,))
    location = cursor.fetchone()
    return jsonify({"location": location})

@app.route('/forgot-password')
def forgot_password():
    return render_template('forgot_password.html')

@app.route('/reset-password', methods=['POST'])
def reset_password():
    try:
        data = request.json
        cursor = db.cursor(dictionary=True)
        
        # Check email exists
        cursor.execute("""
            SELECT * FROM users WHERE email = %s
        """, (data['email'],))
        user = cursor.fetchone()
        
        if not user:
            return jsonify({
                "success": False,
                "message": "Email not found! Please register first."
            })
        
        # Update password
        cursor.execute("""
            UPDATE users SET password = %s 
            WHERE email = %s
        """, (data['password'], data['email']))
        db.commit()
        
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})
    
@app.route('/health-history/<int:parent_id>')
def health_history(parent_id):
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT * FROM health_checkin
        WHERE parent_id = %s
        ORDER BY created_at DESC
        LIMIT 10
    """, (parent_id,))
    history = cursor.fetchall()
    return jsonify({"history": history})

@app.route('/clear-alerts', methods=['POST'])
def clear_alerts():
    cursor = db.cursor()
    cursor.execute("UPDATE alerts SET is_read = TRUE")
    db.commit()
    return jsonify({"message": "Cleared!"})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)