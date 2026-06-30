from flask import Blueprint, render_template, session, redirect

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/admin/dashboard')
def dashboard():
    if not session.get('logged_in'): return redirect('/admin/login')
    return render_template('admin/dashboard.html')