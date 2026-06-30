from Backend.utama.utama import utama_bp
from Backend.admin.projects import projects_bp
from Backend.admin.experience import experience_bp
from Backend.admin.skills import skills_bp
from Backend.admin.profiles import profiles_bp
from Backend.admin.dashboard import dashboard_bp
from Backend.admin.login import login_bp
from flask import Flask
from config import Config
from model import db, Profile, Skill, Experience, Project
import cloudinary

app = Flask(
    __name__,
    template_folder='Frontend',
    static_folder='Frontend',
    static_url_path='/Frontend')
app.config.from_object(Config)

db.init_app(app)

cloudinary.config(
    cloud_name=app.config.get("CLOUDINARY_CLOUD_NAME"),
    api_key=app.config.get("CLOUDINARY_API_KEY"),
    api_secret=app.config.get("CLOUDINARY_API_SECRET")
)

with app.app_context():
    db.create_all()
    if not Profile.query.first():
        db.session.add(
            Profile(  # type: ignore
                name="Elissya Zalfa Aqila",
                title="Information Systems Student",
                about="Halo! Saya adalah mahasiswi Sistem Informasi yang menyukai UI/UX Design dan Web Development dengan tema aesthetic.",
                avatar_url="https://images.unsplash.com/photo-1534528741775-53994a69daeb?q=80&w=256"))
        db.session.add(Skill(name="Python & Flask", percentage=85))  # type: ignore
        db.session.add(Skill(name="HTML & CSS Custom", percentage=90))  # type: ignore
        db.session.add(Skill(name="Business Process (BPMN)", percentage=75))  # type: ignore
        db.session.add(
            Experience(  # type: ignore
                company="HMP Sistem Informasi",
                role="Secretary",
                duration="2025 - Sekarang",
                description="Mengelola dokumentasi organisasi dan proposal kegiatan."))
        db.session.add(
            Experience(  # type: ignore
                company="Techpreneurcom: IGNITE",
                role="Event Branding Committee",
                duration="2026",
                description="Merancang konsep visual dan materi promosi kompetisi."))
        db.session.add(
            Project(  # type: ignore
                title="Knowledge Management System",
                description="Sistem manajemen pengetahuan sekolah berbasis Next.js dan React.",
                image_url="https://images.unsplash.com/photo-1516321318423-f06f85e504b3?q=80&w=400",
                project_url="#"))
        db.session.add(
            Project(  # type: ignore
                title="Digital Ethics Audit Platform",
                description="Analisis kepatuhan privasi data pada marketplace besar.",
                image_url="https://images.unsplash.com/photo-1563986768609-322da13575f3?q=80&w=400",
                project_url="#"))
        db.session.commit()

# Register Blueprints

app.register_blueprint(login_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(profiles_bp)
app.register_blueprint(skills_bp)
app.register_blueprint(experience_bp)
app.register_blueprint(projects_bp)
app.register_blueprint(utama_bp)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
