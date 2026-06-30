import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "default-pink-key")
    CLOUDINARY_CLOUD_NAME = os.getenv("CLOUDINARY_CLOUD_NAME")
    CLOUDINARY_API_KEY = os.getenv("CLOUDINARY_API_KEY")
    CLOUDINARY_API_SECRET = os.getenv("CLOUDINARY_API_SECRET")
    RESEND_API_KEY = os.getenv("RESEND_API_KEY")

    TIDB_HOST = os.getenv("TIDB_HOST")
    TIDB_PORT = os.getenv("TIDB_PORT")
    TIDB_USERNAME = os.getenv("TIDB_USERNAME")
    TIDB_PASSWORD = os.getenv("TIDB_PASSWORD")
    TIDB_DATABASE = os.getenv("TIDB_DATABASE")
    
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{TIDB_USERNAME}:{TIDB_PASSWORD}@{TIDB_HOST}:{TIDB_PORT}/{TIDB_DATABASE}?ssl_verify_cert=true&ssl_verify_identity=true"
    SQLALCHEMY_TRACK_MODIFICATIONS = False