from flask import Blueprint, request, jsonify, render_template, session
import model
import os
from werkzeug.utils import secure_filename

profiles_bp = Blueprint('profiles_admin', __name__)

@profiles_bp.route('/admin/profiles')
def profiles_page():
    if not session.get('logged_in'): return render_template('admin/login.html')
    return render_template('admin/profiles.html')

@profiles_bp.route('/api/profile', methods=['GET', 'POST'])
def api_profile():
    if request.method == 'GET':
        return jsonify(model.get_profile())
    
    if not session.get('logged_in'): return jsonify({"error": "Unauthorized"}), 401
    
    data = request.form
    avatar_url = model.get_profile()['avatar_url']

    # Handle file upload
    if 'avatar_file' in request.files:
        file = request.files['avatar_file']
        if file and file.filename:
            filename = secure_filename(file.filename)
            upload_folder = os.path.join('Frontend', 'uploads')
            os.makedirs(upload_folder, exist_ok=True)
            file.save(os.path.join(upload_folder, filename))
            avatar_url = f'/Frontend/uploads/{filename}'
    elif data.get('avatar_url'):
        avatar_url = data.get('avatar_url')
    
    model.update_profile({
        "name": data.get('name'),
        "title": data.get('title'),
        "about": data.get('about'),
        "avatar_url": avatar_url
    })
    return jsonify({"status": "success"})