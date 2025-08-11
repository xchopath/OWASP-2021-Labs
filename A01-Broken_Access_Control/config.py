class Config:
    SECRET_KEY = 'super-secret-key'
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:postgres@db:5432/broken_access_lab'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
