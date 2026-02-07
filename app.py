"""
LinkPage MVP - Flask Application
A simple Linktree-style profile page app
"""
from flask import Flask, render_template, abort
import os
from database import get_profile_data, init_db

app = Flask(__name__)

# Configuration
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload directories exist
os.makedirs('static/uploads/profile', exist_ok=True)
os.makedirs('static/uploads/portfolio', exist_ok=True)


@app.route('/')
def index():
    """Homepage - redirects to default profile for MVP"""
    # For MVP, we'll just redirect to a default username
    # In production, this could be a landing page
    return render_template('profile.html', data=get_profile_data('johndoe'))


@app.route('/u/<username>')
def profile(username):
    """Display profile page for a given username"""
    data = get_profile_data(username)
    
    if not data:
        abort(404)  # User not found
    
    return render_template('profile.html', data=data)


@app.errorhandler(404)
def page_not_found(e):
    """Custom 404 page"""
    return '<h1>404 - Profile Not Found</h1><p>This profile doesn\'t exist.</p>', 404

# =========================================================================
#                       NEW ROUTS
# =========================================================================

@app.route('/p/<unique_id>')  # Acceso vía NFC
def profile_by_nfc(unique_id):
    """Acceso desde NFC tag - registra analytics"""
    user = get_user_by_unique_id(unique_id)
    if user:
        log_visit(user.id, visit_type='nfc')
        return render_template('profile.html', data=user)
    abort(404)

@app.route('/@<username>')    # Acceso directo
def profile_by_username(username):
    """Acceso directo por nombre de usuario"""
    user = get_user_by_username(username)
    if user:
        log_visit(user.id, visit_type='direct')
        return render_template('profile.html', data=user)
    abort(404)

@app.route('/tag/<tag_uid>')  # Validación de tag
def tag_redirect(tag_uid):
    """Redirige desde UID del chip al perfil"""
    tag = get_nfc_tag(tag_uid)
    if tag and tag.user_id:
        return redirect(f'/p/{tag.user.unique_id}')
    abort(404)


if __name__ == '__main__':
    # Initialize database on first run
    init_db()
    
    # Run the development server
    app.run(debug=True, host='0.0.0.0', port=5000)