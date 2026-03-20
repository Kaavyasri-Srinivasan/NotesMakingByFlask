from flask import Blueprint, render_template, request, flash, redirect, url_for
from .models import User
from . import db
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, login_required, logout_user, current_user


auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = User.query.filter_by(email=email).first()

        if not user:
            flash('No account with that email exists.', category='error')
        elif not check_password_hash(user.password, password):
            flash('Incorrect password. Try again.', category='error')
        else:
            login_user(user, remember=True)
            flash('Logged in successfully!', category='success')
            return redirect(url_for('views.home'))

    return render_template('login.html',user=current_user)

@auth.route('/logout')
@login_required
def logout():
    flash('Logged out.', category='info')
    logout_user()
    return redirect(url_for('auth.login'))

@auth.route('/sign-up', methods=['GET', 'POST'])
def sign_up():
    if request.method == 'POST':
        email = request.form.get('email')
        first_name = request.form.get('first_name')
        password1 = request.form.get('password1')
        password2 = request.form.get('password2')

        if not email or len(email) < 4:
            flash("Email must be greater than 4 characters.", category='error')
        elif not first_name or len(first_name) < 2:
            flash("First name must be greater than 2 characters.", category='error')
        elif password1 != password2:
            flash("Passwords don't match.", category='error')
        elif not password1 or len(password1) < 7:
            flash("Password must be at least 7 characters long.", category='error')
        elif User.query.filter_by(email=email).first():
            flash('Email already exists.', category='error')
        else:
            new_user = User(
                email=email,
                first_name=first_name,
                password=generate_password_hash(password1, method='pbkdf2:sha256')
            )
            db.session.add(new_user)
            db.session.commit()
            flash("Account created!", category="success")
            return redirect(url_for('auth.login'))

    return render_template('sign_up.html',user=current_user)
