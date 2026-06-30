from flask import Blueprint, render_template, request, jsonify, current_app
import resend

utama_bp = Blueprint('utama', __name__)

@utama_bp.route('/')
def index():
    return render_template('utama/index.html')

@utama_bp.route('/api/contact', methods=['POST'])
def contact():
    data = request.json or request.form
    name = data.get('name', 'Unknown')
    email = data.get('email', 'Unknown')
    message = data.get('message', '')

    resend.api_key = current_app.config.get("RESEND_API_KEY")

    try:
        resend.Emails.send({
            "from": "onboarding@resend.dev",
            "to": ["elissyazalfaa@gmail.com"], # You can change this to your email
            "subject": f"Pesan Baru dari {name}",
            "html": f"<p><strong>Nama:</strong> {name}</p><p><strong>Email:</strong> {email}</p><p><strong>Pesan:</strong><br>{message}</p>"
        })
        return jsonify({"status": "success", "message": "Your message was sent successfully!"})
    except Exception as e:
        print(f"Resend error: {e}")
        return jsonify({"status": "error", "message": "Failed to send message."}), 500