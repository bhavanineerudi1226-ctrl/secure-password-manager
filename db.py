from flask_sqlalchemy import SQLAlchemy
db=SQLAlchemy()
class VaultUser(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(80),unique=True,nullable=False)
    password_hash=db.Column(db.String(255),nullable=False)
    totp_secret=db.Column(db.String(64),nullable=False)
    two_factor_enabled=db.Column(db.Boolean,default=False,nullable=False)
class VaultEntry(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    user_id=db.Column(db.Integer,db.ForeignKey("vault_user.id"),nullable=False,index=True)
    site=db.Column(db.String(200),nullable=False)
    site_username=db.Column(db.String(200),nullable=True)
    secret_ciphertext=db.Column(db.Text,nullable=False)
