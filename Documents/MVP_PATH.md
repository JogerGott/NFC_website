# 📅 PLAN DE DESARROLLO INMEDIATO - Próximas 2 Semanas

## Objetivo Sprint 1-2
**Entregar 5 perfiles piloto funcionales con integración NFC completa**

---

## 🎯 Entregables Finales

Al terminar estas 2 semanas tendremos:

✅ Sistema multi-usuario funcional  
✅ Panel de administración para cada usuario  
✅ Sistema de carga de imágenes  
✅ 5 perfiles completamente configurados  
✅ 5 tags NFC programados y funcionando  
✅ Sistema de analytics básico  
✅ Deploy en servidor de pruebas  
✅ Documentación de uso  

---

## 📆 Cronograma Detallado

### SEMANA 1: Core Development

#### 🔨 Día 1-2: Actualización Base de Datos

**Tareas:**
1. Crear nuevo esquema de BD multi-usuario
2. Scripts de migración desde SQLite actual
3. Poblar con 5 usuarios de prueba
4. Asociar tablas relacionales

**Archivos a crear/modificar:**
- `migrations/001_multiuser_schema.sql`
- `database.py` (actualizar con SQLAlchemy)
- `models/user.py`
- `models/nfc_tag.py`
- `models/social_link.py`
- `models/custom_button.py`
- `models/portfolio_item.py`
- `models/analytics.py`

**Scripts:**
```bash
# Migración de datos
python scripts/migrate_to_multiuser.py

# Seed de 5 usuarios
python scripts/seed_pilot_users.py
```

**Criterio de éxito:**
- [ ] Base de datos con 5 usuarios activos
- [ ] Todas las relaciones funcionando
- [ ] Queries optimizados con índices

---

#### 🔨 Día 3-4: Sistema de Rutas NFC

**Tareas:**
1. Implementar rutas `/tag/<uid>`, `/p/<unique_id>`, `/@<username>`
2. Sistema de redirección inteligente
3. Logging de analytics en cada visita
4. Manejo de errores (404s amigables)

**Archivos a crear/modificar:**
- `routes/nfc.py`
- `routes/profile.py`
- `services/nfc_service.py`
- `services/analytics_service.py`
- `templates/404.html` (personalizada)

**Código ejemplo:**
```python
# routes/nfc.py
@app.route('/tag/<tag_uid>')
def tag_redirect(tag_uid):
    """Redirección desde NFC tag"""
    tag = NFCTag.query.filter_by(
        tag_uid=tag_uid.upper(), 
        is_active=True
    ).first_or_404()
    
    # Log analytics
    log_visit(
        user_id=tag.user_id,
        visit_type='nfc',
        tag_uid=tag_uid
    )
    
    # Incrementar contador del tag
    tag.increment_scan()
    
    return redirect(f'/p/{tag.user.unique_id}')

@app.route('/p/<unique_id>')
def profile_nfc(unique_id):
    """Perfil accedido vía NFC"""
    user = User.query.filter_by(
        unique_id=unique_id, 
        is_active=True
    ).first_or_404()
    
    # Log analytics si no viene de redirect interno
    if not request.referrer or 'tag/' not in request.referrer:
        log_visit(user_id=user.id, visit_type='direct')
    
    return render_profile(user)

@app.route('/@<username>')
def profile_username(username):
    """Perfil accedido directamente"""
    user = User.query.filter_by(
        username=username, 
        is_active=True
    ).first_or_404()
    
    log_visit(user_id=user.id, visit_type='direct')
    return render_profile(user)
```

**Testing:**
```bash
# Simular escaneo NFC
curl http://localhost:5000/tag/04E12A3B5C6D80

# Verificar redirección
curl -I http://localhost:5000/tag/04E12A3B5C6D80

# Verificar analytics
python scripts/check_analytics.py
```

**Criterio de éxito:**
- [ ] Todas las rutas funcionando
- [ ] Redirección correcta
- [ ] Analytics registrando visitas
- [ ] Manejo de errores OK

---

#### 🔨 Día 5-6: Sistema de Carga de Imágenes

**Tareas:**
1. Endpoint de upload de imágenes
2. Validación de archivos
3. Optimización automática (resize, compress)
4. Almacenamiento organizado
5. Generación de thumbnails

**Archivos a crear/modificar:**
- `routes/upload.py`
- `services/image_processor.py`
- `utils/file_validator.py`

**Dependencias:**
```bash
pip install Pillow
```

**Código ejemplo:**
```python
# services/image_processor.py
from PIL import Image
import os
from werkzeug.utils import secure_filename

class ImageProcessor:
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
    MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB
    
    @staticmethod
    def optimize_profile_picture(image_path):
        """Optimiza foto de perfil: 400x400px, 85% quality"""
        img = Image.open(image_path)
        
        # Convertir RGBA a RGB
        if img.mode in ('RGBA', 'LA', 'P'):
            background = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
            img = background
        
        # Resize manteniendo aspect ratio
        img.thumbnail((400, 400), Image.LANCZOS)
        
        # Guardar optimizado
        img.save(image_path, 'JPEG', quality=85, optimize=True)
        return img.size
    
    @staticmethod
    def optimize_portfolio_image(image_path):
        """Optimiza imagen de portafolio: max 1200px, 90% quality"""
        img = Image.open(image_path)
        
        if img.mode in ('RGBA', 'LA', 'P'):
            background = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
            img = background
        
        # Resize si es muy grande
        max_size = 1200
        if img.width > max_size or img.height > max_size:
            img.thumbnail((max_size, max_size), Image.LANCZOS)
        
        img.save(image_path, 'JPEG', quality=90, optimize=True)
        return img.size

# routes/upload.py
@app.route('/api/upload/profile-picture', methods=['POST'])
@login_required
def upload_profile_picture():
    """Sube y optimiza foto de perfil"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type'}), 400
    
    # Generar nombre único
    ext = file.filename.rsplit('.', 1)[1].lower()
    filename = f"{current_user.username}_profile_{int(time.time())}.{ext}"
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], 'profile', filename)
    
    # Guardar archivo
    file.save(filepath)
    
    # Optimizar
    try:
        ImageProcessor.optimize_profile_picture(filepath)
    except Exception as e:
        os.remove(filepath)
        return jsonify({'error': f'Image processing failed: {str(e)}'}), 500
    
    # Actualizar usuario
    old_picture = current_user.profile_picture
    current_user.profile_picture = f'uploads/profile/{filename}'
    db.session.commit()
    
    # Borrar imagen anterior
    if old_picture and os.path.exists(os.path.join('static', old_picture)):
        os.remove(os.path.join('static', old_picture))
    
    return jsonify({
        'success': True,
        'url': url_for('static', filename=current_user.profile_picture)
    })
```

**Testing:**
```bash
# Test de upload
curl -X POST -F "file=@test_image.jpg" \
  http://localhost:5000/api/upload/profile-picture \
  -H "Authorization: Bearer YOUR_TOKEN"

# Verificar optimización
python scripts/test_image_optimization.py
```

**Criterio de éxito:**
- [ ] Upload funcionando
- [ ] Validación correcta
- [ ] Optimización automática
- [ ] Manejo de errores
- [ ] Limpieza de archivos antiguos

---

#### 🔨 Día 7-8: Panel de Administración

**Tareas:**
1. Login básico (PIN de 4 dígitos temporal)
2. Dashboard simple
3. Formularios de edición
4. Preview en tiempo real
5. Gestión de contenido

**Archivos a crear/modificar:**
- `routes/admin.py`
- `templates/admin/dashboard.html`
- `templates/admin/edit_profile.html`
- `templates/admin/login.html`
- `static/css/admin.css`
- `static/js/admin.js`

**Features:**
- Editar información básica
- Subir foto de perfil
- Agregar/editar/eliminar links sociales
- Agregar/editar/eliminar botones custom
- Subir imágenes a portafolio
- Reordenar elementos (drag & drop simple)
- Ver analytics básico

**Wireframe del Dashboard:**
```
┌─────────────────────────────────────────────┐
│ 🏠 Dashboard - @username                    │
├─────────────────────────────────────────────┤
│                                             │
│  📊 Estadísticas                            │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐   │
│  │ 👁️ 127   │ │ 🔗 45    │ │ 📱 89%   │   │
│  │ Visitas  │ │ Clicks   │ │ Mobile   │   │
│  └──────────┘ └──────────┘ └──────────┘   │
│                                             │
│  ✏️ Editar Perfil                           │
│  ┌─────────────────────────────────────┐   │
│  │ Foto de perfil    [Upload]          │   │
│  │ Nombre            [________]        │   │
│  │ Bio               [________]        │   │
│  │                   [Guardar]         │   │
│  └─────────────────────────────────────┘   │
│                                             │
│  🔗 Links Sociales                          │
│  [+ Agregar]                                │
│  • Instagram → https://...  [✏️] [🗑️]      │
│  • Twitter   → https://...  [✏️] [🗑️]      │
│                                             │
│  🎯 Botones Custom                          │
│  [+ Agregar]                                │
│  • Mi Portfolio → https://... [✏️] [🗑️]    │
│                                             │
│  🖼️ Portafolio                              │
│  [+ Subir imagen]                           │
│  [img] [img] [img]                          │
│                                             │
│  👁️ Preview                                 │
│  [Ver mi perfil público]                    │
│                                             │
└─────────────────────────────────────────────┘
```

**Criterio de éxito:**
- [ ] Login funcionando
- [ ] Edición de perfil OK
- [ ] Upload de imágenes integrado
- [ ] CRUD de links y botones
- [ ] Preview funcional
- [ ] Mobile-friendly

---

### SEMANA 2: Testing & Deployment

#### 🔨 Día 9-10: Configuración de 5 Perfiles Piloto

**Tareas:**
1. Crear cuentas para 5 usuarios
2. Configurar perfiles completos
3. Subir contenido real
4. Personalizar cada perfil
5. Testing exhaustivo

**5 Perfiles Piloto:**

**Piloto 1: Diseñador Gráfico**
- Username: `@maria_design`
- 8 links sociales (Instagram, Behance, Dribbble, etc.)
- 3 botones custom (Portfolio, Contacto, Tarifas)
- 12 imágenes en portafolio

**Piloto 2: Músico**
- Username: `@carlos_music`
- 6 links sociales (Spotify, YouTube, SoundCloud, etc.)
- 4 botones custom (Tour dates, Merch, Booking)
- 8 fotos/videos en portafolio

**Piloto 3: Fotógrafo**
- Username: `@ana_photo`
- 5 links sociales
- 3 botones custom (Packages, Contact, Shop)
- 20 imágenes en portafolio

**Piloto 4: Emprendedor**
- Username: `@juan_startup`
- 7 links sociales (LinkedIn, Medium, Twitter, etc.)
- 5 botones custom (Pitch deck, Demo, Contact, Newsletter, Blog)
- 6 imágenes en portafolio

**Piloto 5: Influencer**
- Username: `@sofia_lifestyle`
- 9 links sociales (Instagram, TikTok, YouTube, etc.)
- 4 botones custom (Brand deals, Amazon shop, Patreon)
- 15 imágenes en portafolio

**Script de setup:**
```python
# scripts/setup_pilot_users.py
PILOT_USERS = [
    {
        'username': 'maria_design',
        'display_name': 'María Rodríguez',
        'bio': 'Diseñadora gráfica & ilustradora ✨',
        'pin': '1234',
        'theme': 'purple'
    },
    # ... resto de usuarios
]

for user_data in PILOT_USERS:
    create_user(user_data)
    setup_default_content(user_data['username'])
```

**Criterio de éxito:**
- [ ] 5 perfiles completamente configurados
- [ ] Contenido real y atractivo
- [ ] Todos los features funcionando
- [ ] Sin errores en ningún perfil

---

#### 🔨 Día 11-12: Programación de NFC Tags

**Tareas:**
1. Leer UID de 5 tags NTAG215
2. Registrar UIDs en base de datos
3. Escribir URLs en los tags
4. Asociar tags con usuarios piloto
5. Testing de escaneo

**Proceso:**

**1. Leer UIDs:**
```bash
# Usar NFC TagInfo (app móvil)
# Documentar UIDs en CSV:

tag_uid,tag_type,assigned_to,description
04E12A3B5C6D80,bracelet,maria_design,Pulsera azul - María
045F7C8D9E2A10,card,carlos_music,Tarjeta negra - Carlos
04A1B2C3D4E5F6,bracelet,ana_photo,Pulsera verde - Ana
047890ABCDEF12,card,juan_startup,Tarjeta blanca - Juan
04234567890ABC,bracelet,sofia_lifestyle,Pulsera rosa - Sofía
```

**2. Registrar en BD:**
```bash
python scripts/register_tags.py tags_pilot.csv
```

**3. Escribir URLs con NFC Tools:**
- Tag 1: `https://tudominio-temp.com/tag/04E12A3B5C6D80`
- Tag 2: `https://tudominio-temp.com/tag/045F7C8D9E2A10`
- Tag 3: `https://tudominio-temp.com/tag/04A1B2C3D4E5F6`
- Tag 4: `https://tudominio-temp.com/tag/047890ABCDEF12`
- Tag 5: `https://tudominio-temp.com/tag/04234567890ABC`

**4. Asociar con usuarios:**
```sql
UPDATE nfc_tags SET user_id = (SELECT id FROM users WHERE username = 'maria_design')
WHERE tag_uid = '04E12A3B5C6D80';
-- Repetir para cada tag
```

**5. Testing checklist:**
```
[ ] Tag 1 → Escaneo → Redirige a perfil de María ✓
[ ] Tag 2 → Escaneo → Redirige a perfil de Carlos ✓
[ ] Tag 3 → Escaneo → Redirige a perfil de Ana ✓
[ ] Tag 4 → Escaneo → Redirige a perfil de Juan ✓
[ ] Tag 5 → Escaneo → Redirige a perfil de Sofía ✓
[ ] Analytics registra cada escaneo ✓
[ ] Funciona en iOS y Android ✓
```

**Criterio de éxito:**
- [ ] 5 tags programados
- [ ] Todos redirigen correctamente
- [ ] Analytics funcionando
- [ ] Tested en múltiples dispositivos

---

#### 🔨 Día 13-14: Deploy & Testing Final

**Tareas:**
1. Deploy en Heroku/Railway
2. Configurar dominio temporal
3. Migrar base de datos
4. Testing en producción
5. Recolectar feedback

**Deploy Steps:**

**1. Preparar para producción:**
```bash
# Crear Procfile
echo "web: gunicorn app:app" > Procfile

# Crear runtime.txt
echo "python-3.10.12" > runtime.txt

# Actualizar requirements.txt
pip freeze > requirements.txt

# Crear .env para producción
cp .env.example .env.production
```

**2. Deploy en Railway:**
```bash
# Instalar Railway CLI
npm install -g @railway/cli

# Login
railway login

# Crear proyecto
railway init

# Deploy
railway up

# Configurar variables de entorno
railway variables set DATABASE_URL=...
railway variables set SECRET_KEY=...
railway variables set FLASK_ENV=production

# Ver logs
railway logs
```

**3. Configurar PostgreSQL:**
```bash
# Railway auto-provisiona PostgreSQL
# Migrar datos:
python scripts/migrate_to_postgres.py

# Verificar migración
python scripts/verify_migration.py
```

**4. Actualizar URLs en NFC tags:**
```
Antes: https://tudominio-temp.com/tag/...
Ahora: https://smartprofile-pilot.up.railway.app/tag/...

# O si ya tienes dominio:
https://pilot.tudominio.com/tag/...
```

**5. Testing en producción:**
```
✓ Escanear los 5 tags NFC
✓ Verificar que todos redirigen
✓ Probar panel admin de cada usuario
✓ Subir imágenes en producción
✓ Verificar analytics
✓ Probar en móvil y desktop
✓ Verificar performance (< 2s load time)
✓ Revisar logs de errores
```

**Criterio de éxito:**
- [ ] App deployada y accesible
- [ ] SSL/HTTPS funcionando
- [ ] Base de datos migrada
- [ ] 5 tags NFC funcionando en producción
- [ ] Analytics operacional
- [ ] Sin errores críticos
- [ ] Performance aceptable

---

## 📊 Métricas de Éxito Sprint 1-2

| Métrica | Objetivo | Status |
|---------|----------|--------|
| Usuarios piloto activos | 5 | ⏳ |
| Tags NFC funcionando | 5/5 | ⏳ |
| Uptime en producción | >95% | ⏳ |
| Tiempo de carga | <2s | ⏳ |
| Errores críticos | 0 | ⏳ |
| Features completadas | 100% | ⏳ |

---

## 🚨 Risk Management

| Riesgo | Probabilidad | Mitigación |
|--------|--------------|------------|
| Tags NFC no llegan a tiempo | Media | Tener tags de respaldo, usar QR como backup |
| Deploy falla | Baja | Testing local exhaustivo, rollback plan |
| Performance issues | Media | Optimización de queries, caching |
| Bugs críticos en producción | Media | Testing riguroso, monitoreo activo |

---

## 📝 Checklist Diario

### Morning Standup (15 min)
- [ ] Revisar progreso del día anterior
- [ ] Definir objetivos del día
- [ ] Identificar blockers

### End of Day (10 min)
- [ ] Commit código del día
- [ ] Actualizar checklist
- [ ] Documentar issues/learnings

---

## 🎁 Entregables Finales

Al final de las 2 semanas tendremos:

### 📦 Código
- [x] Repositorio Git organizado
- [x] Código documentado
- [x] Tests básicos

### 🌐 Aplicación
- [x] App en producción (Railway/Heroku)
- [x] 5 perfiles funcionales
- [x] Panel admin operacional
- [x] Sistema NFC completo

### 📱 Hardware
- [x] 5 tags NFC programados
- [x] Documentación de cada tag
- [x] Backup de UIDs

### 📚 Documentación
- [x] Manual de usuario
- [x] Guía de administración
- [x] Troubleshooting guide
- [x] API documentation (básica)

### 📊 Analytics
- [x] Dashboard básico funcionando
- [x] Tracking de visitas
- [x] Tracking de clicks

---

## 🎯 Post-Sprint: Próximos Pasos

Una vez completado este sprint:

1. **Semana 3:** Recolectar feedback de usuarios piloto
2. **Semana 4:** Iteración basada en feedback
3. **Mes 2:** Escalamiento a 50 usuarios
4. **Mes 3:** Lanzamiento público beta

---

## 📞 Contactos y Recursos

### Desarrollo
- **Repository:** github.com/yourproject/smartprofile
- **Deploy:** railway.app/dashboard
- **Database:** PostgreSQL en Railway

### NFC
- **Tags:** [Link a proveedor]
- **App:** NFC Tools (iOS/Android)
- **Docs:** Ver GUIA_NFC_NTAG215.md

### Support
- **Issues:** GitHub Issues
- **Docs:** /docs folder
- **Contact:** team@smartprofile.com

---

**Sprint:** 1-2  
**Duration:** 14 días  
**Start Date:** TBD  
**End Date:** TBD  
**Status:** 🟡 Pending Start