from flask import Blueprint, request, jsonify, render_template, session
import model
import os
from werkzeug.utils import secure_filename
import cloudinary.uploader

projects_bp = Blueprint('projects_admin', __name__)

@projects_bp.route('/admin/projects')
def projects_page():
    if not session.get('logged_in'): return render_template('admin/login.html')
    return render_template('admin/projects.html')

@projects_bp.route('/api/projects', methods=['GET', 'POST'])
def api_projects():
    if request.method == 'GET':
        return jsonify(model.get_projects())
    
    if not session.get('logged_in'): return jsonify({"error": "Unauthorized"}), 401
    
    data = request.form
    # Gambar default dummy
    img_url = "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?q=80&w=400"
    
    if 'image_file' in request.files:
        file = request.files['image_file']
        if file and file.filename:
            try:
                upload_result = cloudinary.uploader.upload(file)
                img_url = upload_result.get("secure_url", img_url)
            except Exception as e:
                print(f"Cloudinary upload error: {e}")
            
    model.add_project(data.get('title'), data.get('description'), img_url, data.get('project_url'))
    return jsonify({"status": "success"})

@projects_bp.route('/api/projects/<int:id>', methods=['DELETE'])
def delete_project(id):
    if not session.get('logged_in'): return jsonify({"error": "Unauthorized"}), 401
    model.delete_project(id)
    return jsonify({"status": "success"})