from flask import Blueprint, request, jsonify, render_template, session
import model

experience_bp = Blueprint('experience_admin', __name__)

@experience_bp.route('/admin/experience')
def experience_page():
    if not session.get('logged_in'): return render_template('admin/login.html')
    return render_template('admin/experience.html')

@experience_bp.route('/api/experience', methods=['GET', 'POST'])
def api_experience():
    if request.method == 'GET':
        return jsonify(model.get_experiences())
    
    if not session.get('logged_in'): return jsonify({"error": "Unauthorized"}), 401
    
    data = request.get_json()
    model.add_experience(data.get('company'), data.get('role'), data.get('duration'), data.get('description'))
    return jsonify({"status": "success"})

@experience_bp.route('/api/experience/<int:id>', methods=['DELETE'])
def delete_experience(id):
    if not session.get('logged_in'): return jsonify({"error": "Unauthorized"}), 401
    model.delete_experience(id)
    return jsonify({"status": "success"})