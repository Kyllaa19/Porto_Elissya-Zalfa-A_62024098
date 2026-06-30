from flask import Blueprint, request, jsonify, render_template, session

login_bp = Blueprint('login', __name__)

@login_bp.route('/admin/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('admin/login.html')
    
    data = request.get_json() or request.form
    username = data.get('username')
    password = data.get('password')
    
    if username == 'admin' and password == 'admin123': # Akun dummy sesuai instruksi
        session['logged_in'] = True
        return jsonify({"status": "success", "message": "Login successful!"})
    return jsonify({"status": "error", "message": "Invalid Username/Password!"}), 401

@login_bp.route('/admin/logout')
def logout():
    session.clear()
    return render_template('admin/login.html')