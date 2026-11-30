import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from db import db, VaultUser, VaultEntry
from vault_crypto import encrypt_value, decrypt_value
from two_factor import new_totp_secret, provisioning_uri, verify_totp

app=Flask(__name__)
app.config["SECRET_KEY"]=os.getenv("SECRET_KEY","dev-only-change-me")
app.config["SQLALCHEMY_DATABASE_URI"]=os.getenv("DATABASE_URL","sqlite:///vault.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
app.config["VAULT_KEY"]=os.getenv("VAULT_KEY","")
db.init_app(app)
with app.app_context(): db.create_all()

def user():
    return db.session.get(VaultUser,session.get("user_id")) if session.get("user_id") else None

@app.get("/")
def index():
    return render_template("index.html",logged=bool(user()))

@app.post("/register")
def register():
    username=request.form.get("username","").strip()
    password=request.form.get("password","")
    if len(username)<3 or len(password)<12:
        flash("Use a username of 3+ characters and a master password of 12+ characters.")
        return redirect(url_for("index"))
    if VaultUser.query.filter_by(username=username).first():
        flash("Username already exists.");return redirect(url_for("index"))
    u=VaultUser(username=username,password_hash=generate_password_hash(password),totp_secret=new_totp_secret())
    db.session.add(u);db.session.commit()
    session["pending_user_id"]=u.id
    return redirect(url_for("setup_2fa"))

@app.get("/setup-2fa")
def setup_2fa():
    u=db.session.get(VaultUser,session.get("pending_user_id"))
    if not u:return redirect(url_for("index"))
    return render_template("setup.html",secret=u.totp_secret,uri=provisioning_uri(u.username,u.totp_secret))

@app.post("/activate-2fa")
def activate_2fa():
    u=db.session.get(VaultUser,session.get("pending_user_id"))
    if not u:return redirect(url_for("index"))
    if verify_totp(u.totp_secret,request.form.get("code","")):
        u.two_factor_enabled=True;db.session.commit()
        session.pop("pending_user_id",None);session["user_id"]=u.id
        return redirect(url_for("vault"))
    flash("Code not valid. Try again.");return redirect(url_for("setup_2fa"))

@app.post("/login")
def login():
    u=VaultUser.query.filter_by(username=request.form.get("username","").strip()).first()
    if not u or not check_password_hash(u.password_hash,request.form.get("password","")):
        flash("Invalid credentials.");return redirect(url_for("index"))
    session["pending_user_id"]=u.id
    return redirect(url_for("verify-login"))

@app.get("/verify-login")
def verify_login():
    if not session.get("pending_user_id"):return redirect(url_for("index"))
    return render_template("verify.html")

@app.post("/verify-login")
def verify_login_post():
    u=db.session.get(VaultUser,session.get("pending_user_id"))
    if not u or not verify_totp(u.totp_secret,request.form.get("code","")):
        flash("Invalid authenticator code.");return redirect(url_for("verify_login"))
    session.pop("pending_user_id",None);session["user_id"]=u.id
    return redirect(url_for("vault"))

@app.get("/vault")
def vault():
    u=user()
    if not u:return redirect(url_for("index"))
    key=app.config["VAULT_KEY"]
    entries=[]
    if key:
        for e in VaultEntry.query.filter_by(user_id=u.id).order_by(VaultEntry.id.desc()).all():
            try: secret=decrypt_value(e.secret_ciphertext,key)
            except Exception: secret="[decryption failed: check VAULT_KEY]"
            entries.append({"id":e.id,"site":e.site,"username":e.site_username,"secret":secret})
    return render_template("vault.html",entries=entries,key_configured=bool(key))

@app.post("/vault/add")
def add_entry():
    u=user()
    if not u:return redirect(url_for("index"))
    key=app.config["VAULT_KEY"]
    if not key:flash("Set VAULT_KEY in your environment first.");return redirect(url_for("vault"))
    site=request.form.get("site","").strip()
    login_name=request.form.get("site_username","").strip()
    secret=request.form.get("secret","")
    if not site or not secret or len(secret)>1000:
        flash("Website and password are required; password must be under 1000 characters.");return redirect(url_for("vault"))
    db.session.add(VaultEntry(user_id=u.id,site=site,site_username=login_name,secret_ciphertext=encrypt_value(secret,key)))
    db.session.commit();return redirect(url_for("vault"))

@app.post("/vault/delete/<int:entry_id>")
def delete_entry(entry_id):
    u=user()
    if not u:return redirect(url_for("index"))
    entry=VaultEntry.query.filter_by(id=entry_id,user_id=u.id).first_or_404()
    db.session.delete(entry);db.session.commit()
    return redirect(url_for("vault"))

@app.get("/logout")
def logout():
    session.clear();return redirect(url_for("index"))

if __name__=="__main__":app.run(debug=False)
