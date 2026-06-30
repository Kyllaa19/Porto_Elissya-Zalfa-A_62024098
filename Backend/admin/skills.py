from flask import Blueprint, request, jsonify, render_template, session
import model

skills_bp = Blueprint('skills_admin', __name__)

@skills_bp.route('/admin/skills')
def skills_page():
    if not session.get('logged_in'): return render_template('admin/login.html')
    return render_template('admin/skills.html')

@skills_bp.route('/api/skills', methods=['GET', 'POST'])
def api_skills():
    if request.method == 'GET':
        return jsonify(model.get_skills())
    
    if not session.get('logged_in'): return jsonify({"error": "Unauthorized"}), 401
    
    data = request.get_json()
    model.add_skill(data.get('name'), data.get('percentage'))
    return jsonify({"status": "success"})

@skills_bp.route('/api/skills/<int:id>', methods=['DELETE'])
def delete_skill(id):
    if not session.get('logged_in'): return jsonify({"error": "Unauthorized"}), 401
    model.delete_skill(id)
    return jsonify({"status": "success"})