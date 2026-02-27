# 🏗️ ARQUITECTURA TÉCNICA - Plataforma NFC Profile

## Diagrama de Arquitectura General

```
┌─────────────────────────────────────────────────────────────┐
│                    CAPA FÍSICA (NFC)                         │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │ Pulsera  │  │ Tarjeta  │  │  Sticker │  │   Tag    │   │
│  │ NTAG215  │  │ NTAG215  │  │ NTAG215  │  │ NTAG215  │   │
│  └─────┬────┘  └─────┬────┘  └─────┬────┘  └─────┬────┘   │
└────────┼─────────────┼─────────────┼─────────────┼─────────┘
         │             │             │             │
         └─────────────┴─────────────┴─────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                  CAPA DE REDIRECCIÓN                         │
│                                                               │
│  Smartphone NFC Reader → URL en chip → Browser              │
│  https://tudominio.com/tag/04E12A3B5C6D80                   │
└───────────────────────────┬─────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    CAPA WEB (FLASK)                          │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  ROUTES & CONTROLLERS                                 │  │
│  │  • /tag/<uid>       → Lookup & redirect               │  │
│  │  • /p/<unique_id>   → Profile display (NFC)          │  │
│  │  • /@<username>     → Profile display (direct)        │  │
│  │  • /admin/...       → Admin panel                     │  │
│  │  • /api/...         → REST API                        │  │
│  └───────────────────────────────────────────────────────┘  │
│                            │                                 │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  BUSINESS LOGIC                                       │  │
│  │  • User management                                    │  │
│  │  • NFC tag association                                │  │
│  │  • File upload & processing                           │  │
│  │  • Analytics logging                                  │  │
│  │  • Authentication                                     │  │
│  └───────────────────────────────────────────────────────┘  │
└───────────────────────────┬─────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                   CAPA DE DATOS                              │
│  ┌────────────────┐  ┌────────────────┐  ┌──────────────┐  │
│  │   PostgreSQL   │  │  File Storage  │  │    Redis     │  │
│  │                │  │   (S3/Local)   │  │   (Cache)    │  │
│  │  • users       │  │  • /uploads/   │  │  • Sessions  │  │
│  │  • nfc_tags    │  │    - profile/  │  │  • Cache     │  │
│  │  • analytics   │  │    - portfolio/│  │              │  │
│  │  • social_...  │  │                │  │              │  │
│  └────────────────┘  └────────────────┘  └──────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                  SERVICIOS EXTERNOS                          │
│  • Email (SendGrid)                                          │
│  • Analytics (Google Analytics, Plausible)                   │
│  • Payment (Stripe)                                          │
│  • CDN (CloudFlare)                                          │
└─────────────────────────────────────────────────────────────┘
```

---

## Estructura de Directorios del Proyecto

```
smartprofile/
├── app/
│   ├── __init__.py                 # Flask app factory
│   ├── config.py                   # Configuraciones por ambiente
│   ├── models/                     # Modelos de base de datos
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── nfc_tag.py
│   │   ├── social_link.py
│   │   ├── custom_button.py
│   │   ├── portfolio_item.py
│   │   └── analytics.py
│   ├── routes/                     # Controladores/Routes
│   │   ├── __init__.py
│   │   ├── profile.py              # Rutas públicas de perfil
│   │   ├── admin.py                # Panel de administración
│   │   ├── nfc.py                  # Gestión de tags NFC
│   │   ├── api.py                  # REST API
│   │   └── auth.py                 # Login/registro
│   ├── services/                   # Lógica de negocio
│   │   ├── __init__.py
│   │   ├── image_processor.py      # Optimización de imágenes
│   │   ├── analytics_service.py    # Tracking
│   │   ├── nfc_service.py          # Gestión NFC
│   │   └── email_service.py        # Emails
│   ├── templates/                  # HTML templates
│   │   ├── base.html
│   │   ├── profile.html
│   │   ├── admin/
│   │   │   ├── dashboard.html
│   │   │   ├── edit_profile.html
│   │   │   └── analytics.html
│   │   └── auth/
│   │       ├── login.html
│   │       └── register.html
│   ├── static/                     # Assets estáticos
│   │   ├── css/
│   │   │   ├── style.css
│   │   │   ├── admin.css
│   │   │   └── themes/
│   │   ├── js/
│   │   │   ├── main.js
│   │   │   └── admin.js
│   │   ├── img/
│   │   └── uploads/                # Subidas de usuarios
│   │       ├── profile/
│   │       └── portfolio/
│   └── utils/                      # Utilidades
│       ├── __init__.py
│       ├── validators.py
│       ├── helpers.py
│       └── decorators.py
├── migrations/                     # Database migrations
├── tests/                          # Tests unitarios
│   ├── test_models.py
│   ├── test_routes.py
│   └── test_services.py
├── docs/                           # Documentación
│   ├── API.md
│   ├── DEPLOYMENT.md
│   └── NFC_SETUP.md
├── scripts/                        # Scripts de utilidad
│   ├── seed_data.py
│   ├── backup_db.py
│   └── deploy.sh
├── .env.example                    # Variables de entorno ejemplo
├── .gitignore
├── requirements.txt                # Dependencias Python
├── Procfile                        # Para Heroku/Railway
├── runtime.txt                     # Versión de Python
└── README.md
```

---

## Modelos de Base de Datos (SQLAlchemy)

### User Model

```python
class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False, index=True)
    unique_id = db.Column(db.String(20), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255))
    
    # Profile info
    display_name = db.Column(db.String(100), nullable=False)
    bio = db.Column(db.Text)
    profile_picture = db.Column(db.String(255))
    
    # Settings
    theme = db.Column(db.String(20), default='default')
    is_active = db.Column(db.Boolean, default=True)
    is_verified = db.Column(db.Boolean, default=False)
    
    # Subscription
    plan = db.Column(db.String(20), default='free')  # free, pro, business
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, onupdate=datetime.utcnow)
    
    # Relationships
    nfc_tags = db.relationship('NFCTag', backref='user', lazy=True)
    social_links = db.relationship('SocialLink', backref='user', lazy=True, 
                                   order_by='SocialLink.display_order')
    custom_buttons = db.relationship('CustomButton', backref='user', lazy=True,
                                     order_by='CustomButton.display_order')
    portfolio_items = db.relationship('PortfolioItem', backref='user', lazy=True,
                                      order_by='PortfolioItem.display_order')
    analytics = db.relationship('Analytics', backref='user', lazy=True)
    
    def generate_unique_id(self):
        """Genera ID único para URLs NFC"""
        import secrets
        return 'nfc-' + secrets.token_urlsafe(8)
    
    def to_dict(self):
        """Serializa a diccionario para API"""
        return {
            'id': self.id,
            'username': self.username,
            'unique_id': self.unique_id,
            'display_name': self.display_name,
            'bio': self.bio,
            'profile_picture': self.profile_picture,
            'theme': self.theme,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
```

### NFCTag Model

```python
class NFCTag(db.Model):
    __tablename__ = 'nfc_tags'
    
    id = db.Column(db.Integer, primary_key=True)
    tag_uid = db.Column(db.String(50), unique=True, nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    
    # Tag metadata
    tag_type = db.Column(db.String(20))  # bracelet, card, sticker
    description = db.Column(db.String(100))
    
    # Status
    is_active = db.Column(db.Boolean, default=True)
    is_locked = db.Column(db.Boolean, default=False)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    assigned_at = db.Column(db.DateTime)
    last_scanned = db.Column(db.DateTime)
    
    # Statistics
    scan_count = db.Column(db.Integer, default=0)
    
    def increment_scan(self):
        """Incrementa contador de escaneos"""
        self.scan_count += 1
        self.last_scanned = datetime.utcnow()
        db.session.commit()
```

### Analytics Model

```python
class Analytics(db.Model):
    __tablename__ = 'analytics'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Visit info
    visit_type = db.Column(db.String(20))  # nfc, direct, qr
    source = db.Column(db.String(50))      # referrer
    
    # Click info (si es click en botón)
    button_type = db.Column(db.String(20))  # social, custom, portfolio
    button_id = db.Column(db.Integer)
    
    # Technical info
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.String(255))
    device_type = db.Column(db.String(20))  # mobile, tablet, desktop
    browser = db.Column(db.String(50))
    os = db.Column(db.String(50))
    
    # Location (opcional)
    country = db.Column(db.String(2))
    city = db.Column(db.String(100))
    
    # Timestamp
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, index=True)
```

---

## API REST Endpoints

### Authentication

```
POST   /api/auth/register          # Crear cuenta
POST   /api/auth/login             # Login
POST   /api/auth/logout            # Logout
POST   /api/auth/refresh           # Refresh token
POST   /api/auth/forgot-password   # Reset password
```

### User Profile

```
GET    /api/profile/@{username}    # Obtener perfil público
GET    /api/profile/me             # Obtener perfil propio
PUT    /api/profile/me             # Actualizar perfil
POST   /api/profile/upload-picture # Subir foto de perfil
DELETE /api/profile/me             # Eliminar cuenta
```

### Social Links

```
GET    /api/social-links           # Listar links
POST   /api/social-links           # Crear link
PUT    /api/social-links/{id}      # Actualizar link
DELETE /api/social-links/{id}      # Eliminar link
POST   /api/social-links/reorder   # Reordenar links
```

### Custom Buttons

```
GET    /api/custom-buttons         # Listar botones
POST   /api/custom-buttons         # Crear botón
PUT    /api/custom-buttons/{id}    # Actualizar botón
DELETE /api/custom-buttons/{id}    # Eliminar botón
POST   /api/custom-buttons/reorder # Reordenar botones
```

### Portfolio

```
GET    /api/portfolio              # Listar items
POST   /api/portfolio              # Subir imagen
PUT    /api/portfolio/{id}         # Actualizar item
DELETE /api/portfolio/{id}         # Eliminar item
POST   /api/portfolio/reorder      # Reordenar items
```

### NFC Tags

```
GET    /api/nfc-tags               # Listar mis tags
POST   /api/nfc-tags               # Registrar nuevo tag
PUT    /api/nfc-tags/{id}          # Actualizar tag
DELETE /api/nfc-tags/{id}          # Desvincular tag
GET    /api/nfc-tags/{uid}/info    # Info pública del tag
```

### Analytics

```
GET    /api/analytics              # Dashboard general
GET    /api/analytics/visits       # Visitas en el tiempo
GET    /api/analytics/clicks       # Clicks en botones
GET    /api/analytics/devices      # Stats de dispositivos
GET    /api/analytics/locations    # Stats geográficas
POST   /api/analytics/export       # Exportar datos
```

---

## Flujo de Datos NFC

### 1. Configuración Inicial del Tag

```
┌──────────────┐
│  NTAG215     │
│  (Vacío)     │
└──────┬───────┘
       │
       ▼
┌──────────────────────────────────────┐
│  App NFC Tools                       │
│  1. Leer UID: 04E12A3B5C6D80        │
│  2. Escribir URL:                    │
│     https://domain.com/tag/04E1...   │
│  3. (Opcional) Bloquear escritura   │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  Backend - Registrar Tag             │
│  POST /api/nfc-tags                  │
│  {                                   │
│    "tag_uid": "04E12A3B5C6D80",     │
│    "tag_type": "bracelet"           │
│  }                                   │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  Database                            │
│  INSERT INTO nfc_tags                │
│  tag_uid, user_id, assigned_at       │
└──────────────────────────────────────┘
```

### 2. Lectura del Tag por Usuario Final

```
┌──────────────┐
│  Smartphone  │
│  acerca NFC  │
└──────┬───────┘
       │
       ▼
┌──────────────────────────────────────┐
│  NTAG215 emite URL                   │
│  https://domain.com/tag/04E1...      │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  Browser abre URL                    │
│  GET /tag/04E12A3B5C6D80            │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  Backend - Lookup Tag                │
│  1. Buscar tag_uid en DB             │
│  2. Obtener user_id asociado         │
│  3. Incrementar scan_count           │
│  4. Log analytics                    │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  Redirect                            │
│  302 → /p/{user.unique_id}          │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  Render Profile                      │
│  • Cargar datos del usuario          │
│  • Aplicar tema                      │
│  • Renderizar template               │
└──────────────────────────────────────┘
```

---

## Seguridad

### Protecciones Implementadas

```python
# 1. CSRF Protection
from flask_wtf.csrf import CSRFProtect
csrf = CSRFProtect(app)

# 2. Rate Limiting
from flask_limiter import Limiter
limiter = Limiter(
    app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route('/api/profile/me', methods=['PUT'])
@limiter.limit("10 per minute")
def update_profile():
    pass

# 3. Input Validation
from flask_wtf import FlaskForm
from wtforms import StringField, validators

class ProfileForm(FlaskForm):
    display_name = StringField('Name', [
        validators.Length(min=2, max=100),
        validators.DataRequired()
    ])
    bio = StringField('Bio', [
        validators.Length(max=500)
    ])

# 4. File Upload Security
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
MAX_FILE_SIZE = 2 * 1024 * 1024  # 2MB

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# 5. SQL Injection Prevention (usando ORM)
# ❌ NUNCA:
query = f"SELECT * FROM users WHERE username = '{username}'"
# ✅ SIEMPRE:
user = User.query.filter_by(username=username).first()

# 6. XSS Prevention (Jinja2 auto-escaping)
# {{ user_input }}  ← Auto-escaped
# {{ user_input | safe }}  ← Solo si confías 100%

# 7. Password Hashing
from werkzeug.security import generate_password_hash, check_password_hash

password_hash = generate_password_hash(password, method='pbkdf2:sha256')
is_valid = check_password_hash(user.password_hash, password)
```

---

## Performance & Optimization

### Caching Strategy

```python
from flask_caching import Cache

cache = Cache(app, config={
    'CACHE_TYPE': 'redis',
    'CACHE_REDIS_URL': os.getenv('REDIS_URL')
})

# Cache de perfil público (5 minutos)
@app.route('/p/<unique_id>')
@cache.cached(timeout=300, key_prefix='profile')
def profile(unique_id):
    user = get_user_by_unique_id(unique_id)
    return render_template('profile.html', user=user)

# Invalidar cache al actualizar
@app.route('/api/profile/me', methods=['PUT'])
def update_profile():
    # ... actualizar datos ...
    cache.delete(f'profile_{current_user.unique_id}')
    return jsonify({'success': True})
```

### Image Optimization

```python
from PIL import Image
import os

def optimize_image(image_path, max_size=(800, 800), quality=85):
    """
    Optimiza imagen para web:
    - Redimensiona manteniendo aspect ratio
    - Comprime con calidad ajustable
    - Convierte a RGB si es necesario
    """
    img = Image.open(image_path)
    
    # Convertir RGBA a RGB si es necesario
    if img.mode in ('RGBA', 'LA', 'P'):
        background = Image.new('RGB', img.size, (255, 255, 255))
        background.paste(img, mask=img.split()[-1])
        img = background
    
    # Redimensionar manteniendo aspect ratio
    img.thumbnail(max_size, Image.LANCZOS)
    
    # Guardar optimizado
    img.save(image_path, 'JPEG', quality=quality, optimize=True)
    
    return img.size

# Uso en upload
@app.route('/api/profile/upload-picture', methods=['POST'])
def upload_picture():
    file = request.files['picture']
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Optimizar
        optimize_image(filepath, max_size=(400, 400))
        
        # Actualizar usuario
        current_user.profile_picture = f'uploads/profile/{filename}'
        db.session.commit()
        
        return jsonify({'success': True, 'url': current_user.profile_picture})
```

### Database Indexing

```sql
-- Índices para queries frecuentes
CREATE INDEX idx_users_username ON users(username);
CREATE INDEX idx_users_unique_id ON users(unique_id);
CREATE INDEX idx_nfc_tags_uid ON nfc_tags(tag_uid);
CREATE INDEX idx_analytics_user_timestamp ON analytics(user_id, timestamp);

-- Índice compuesto para búsquedas complejas
CREATE INDEX idx_analytics_lookup ON analytics(user_id, visit_type, timestamp);
```

---

## Deployment Checklist

### Pre-Deployment

- [ ] Todas las variables de entorno configuradas
- [ ] Base de datos migrada y respaldada
- [ ] Tests pasando (mínimo 80% coverage)
- [ ] SSL/HTTPS configurado
- [ ] CORS configurado correctamente
- [ ] Rate limiting activado
- [ ] Logging configurado
- [ ] Error monitoring (Sentry)
- [ ] Backups automáticos configurados

### Post-Deployment

- [ ] Smoke tests en producción
- [ ] Monitoreo de errores activo
- [ ] Analytics funcionando
- [ ] Email notifications funcionando
- [ ] Uptime monitoring configurado
- [ ] DNS propagado correctamente
- [ ] CDN configurado (CloudFlare)
- [ ] Documentación actualizada

---

## Monitoring & Logging

```python
import logging
from logging.handlers import RotatingFileHandler

# Configurar logging
if not app.debug:
    file_handler = RotatingFileHandler(
        'logs/smartprofile.log', 
        maxBytes=10240000, 
        backupCount=10
    )
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    file_handler.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)
    app.logger.info('SmartProfile startup')

# Uso
@app.route('/p/<unique_id>')
def profile(unique_id):
    try:
        user = get_user_by_unique_id(unique_id)
        if not user:
            app.logger.warning(f'Profile not found: {unique_id}')
            abort(404)
        app.logger.info(f'Profile viewed: {user.username}')
        return render_template('profile.html', user=user)
    except Exception as e:
        app.logger.error(f'Error rendering profile {unique_id}: {str(e)}')
        raise
```

---

**Documento:** Arquitectura Técnica v1.0  
**Fecha:** 2026-02-07  
**Mantenido por:** Equipo de desarrollo