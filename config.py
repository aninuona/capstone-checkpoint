import os

# Absolute path to the directory containing this file
_BASE_DIR = os.path.abspath(os.path.dirname(os.path.realpath(__file__)))
_DB_PATH  = os.path.join(_BASE_DIR, "syllabus.db")

class DevelopmentConfig:
    # Secret key for session security, CHANGE BEFORE FINAL
    SECRET_KEY = os.environ.get("SECRET_KEY", "change-me-before-deploying")

    SECRET_KEY = os.environ.get("SECRET_KEY", "change-me-before-deploying")
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + _DB_PATH

    # SQLALCHEMY_DATABASE_URI = "sqlite:///syllabus.db"

    # Disable modification tracking to save memory
    SQLALCHEMY_TRACK_MODIFICATIONS = False



    DEBUG = True


class ProductionConfig:
    SECRET_KEY = os.environ.get("SECRET_KEY")
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = False


# Dictionary so app.py can look up the right config by environment name
config = {
    "development": DevelopmentConfig,
    "production":  ProductionConfig,
}
