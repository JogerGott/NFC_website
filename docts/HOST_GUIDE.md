# 🌐 GUÍA DE HOSTING Y DOMINIO - SmartProfile NFC

## Resumen Ejecutivo

**Recomendación para MVP (5 perfiles piloto):**
- **Hosting:** Railway.app
- **Dominio:** .link extension
- **Costo estimado:** $15-25/mes total
- **Tiempo de setup:** 1-2 horas

---

## 🏆 Comparativa de Plataformas de Hosting

### Railway.app ⭐ **RECOMENDADO PARA MVP**

**Pros:**
- ✅ Deploy automático desde GitHub
- ✅ PostgreSQL incluido gratis
- ✅ SSL automático
- ✅ Muy fácil de usar
- ✅ Logs en tiempo real
- ✅ Auto-scaling
- ✅ $5 de crédito gratis al empezar

**Contras:**
- ❌ Más caro a largo plazo ($10-20/mes)
- ❌ Comunidad más pequeña

**Pricing:**
- Starter: $5/mes (incluye DB)
- Developer: $10/mes (más recursos)
- Team: $20/mes (colaboración)

**Ideal para:**
- MVP y validación rápida
- 5-100 usuarios
- Proyectos que necesitan velocidad de deploy

**Setup:**
```bash
# 1. Instalar CLI
npm install -g @railway/cli

# 2. Login
railway login

# 3. Crear proyecto
railway init

# 4. Conectar GitHub repo
railway link

# 5. Deploy
git push

# Listo! Tu app está en: xxx.up.railway.app
```

---

### Render.com ⭐ **ALTERNATIVA SÓLIDA**

**Pros:**
- ✅ Free tier generoso
- ✅ PostgreSQL free (hasta 90 días)
- ✅ SSL automático
- ✅ Auto-deploy desde Git
- ✅ Buena documentación

**Contras:**
- ❌ Free tier se "duerme" con inactividad
- ❌ Bases de datos free expiran

**Pricing:**
- Free: $0 (con limitaciones)
- Starter: $7/mes
- Standard: $15/mes + $7/mes DB

**Ideal para:**
- Testing inicial gratuito
- Proyectos pequeños con presupuesto limitado

---

### Heroku 🟡 **OPCIÓN TRADICIONAL**

**Pros:**
- ✅ Muy conocido y estable
- ✅ Mucha documentación
- ✅ Add-ons abundantes
- ✅ Fácil escalamiento

**Contras:**
- ❌ Ya no hay free tier
- ❌ Más caro que alternativas
- ❌ UI algo anticuada

**Pricing:**
- Eco: $5/mes (se duerme)
- Basic: $7/mes
- Standard: $25/mes
- PostgreSQL: $9/mes adicional

**Ideal para:**
- Equipos con experiencia en Heroku
- Proyectos enterprise

---

### DigitalOcean 🔵 **PARA MÁS CONTROL**

**Pros:**
- ✅ Control total del servidor
- ✅ Precio predecible ($5-10/mes)
- ✅ Buena performance
- ✅ App Platform (PaaS)

**Contras:**
- ❌ Requiere más configuración
- ❌ Necesitas conocimientos de DevOps
- ❌ Mantenimiento manual

**Pricing:**
- Droplet básico: $6/mes
- App Platform: $5/mes + DB $15/mes
- Managed PostgreSQL: $15/mes

**Ideal para:**
- Desarrolladores con experiencia
- Proyectos que requieren customización
- Presupuesto limitado a largo plazo

---

### Vercel / Netlify ❌ **NO RECOMENDADO**

**Por qué NO:**
- Solo para sitios estáticos o serverless
- Flask no es ideal para estas plataformas
- Requeriría reescribir en Next.js/Node.js

---

## 📊 Tabla Comparativa

| Feature | Railway | Render | Heroku | DigitalOcean |
|---------|---------|--------|--------|--------------|
| **Ease of use** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| **Price (MVP)** | $10/mes | $7/mes | $16/mes | $20/mes |
| **Free tier** | $5 crédito | Sí* | No | No |
| **PostgreSQL** | Incluido | $7/mes | $9/mes | $15/mes |
| **SSL** | Auto | Auto | Auto | Manual |
| **Deploy speed** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| **Scaling** | Auto | Auto | Manual | Manual |
| **Support** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |

*Con limitaciones

---

## 🌍 Recomendaciones de Dominio

### Extensiones Recomendadas

#### .link - ⭐ **MEJOR OPCIÓN**
- **Precio:** $15-20/año
- **Pro:** Perfecto para el concepto (link = enlace)
- **Ejemplos:**
  - `smartprofile.link`
  - `nfcprofile.link`
  - `myprofile.link`
  - `linkme.link`
  - `profilelink.link`

#### .me - ⭐ **EXCELENTE ALTERNATIVA**
- **Precio:** $20-25/año
- **Pro:** Personal branding
- **Ejemplos:**
  - `profile.me`
  - `linkme.me`
  - `nfc.me`
  - `smartprofile.me`

#### .io - 🟡 **TECH STARTUP**
- **Precio:** $35-40/año
- **Pro:** Asociado con tech
- **Ejemplos:**
  - `smartprofile.io`
  - `nfclink.io`

#### .com - 🟢 **TRADICIONAL**
- **Precio:** $12-15/año
- **Pro:** Más confiable
- **Contras:** Nombres populares ya tomados
- **Ejemplos:**
  - `nfcsmartprofile.com`
  - `profilenfc.com`

#### .app - 🟡 **MODERN**
- **Precio:** $15-20/año
- **Pro:** Moderno, requiere HTTPS (perfecto para nosotros)
- **Ejemplos:**
  - `smartprofile.app`
  - `nfcprofile.app`

---

### Sugerencias de Nombres

**Nombres cortos (ideales para NFC):**
```
smp.link         ← Super corto! (smart profile)
nfcp.link        ← NFC Profile
pnfc.link        ← Profile NFC
linkme.link      ← Descriptivo
taplink.link     ← Acción (tap = tocar NFC)
```

**Nombres descriptivos:**
```
smartprofile.link
nfcprofile.me
mysmartcard.link
profilecard.link
nfcbusiness.link
```

**Nombres creativos:**
```
onelink.me
alltap.link
tapme.link
quicklink.me
instanfc.link
```

---

### Registradores Recomendados

#### 1. Namecheap ⭐ **RECOMENDADO**
- **Precio:** Competitivo
- **Pros:** UI simple, soporte bueno, sin costos ocultos
- **WhoisGuard:** Gratis primer año
- **Link:** https://www.namecheap.com

#### 2. Cloudflare Registrar
- **Precio:** Al costo (más barato)
- **Pros:** Sin markup, DNS incluido, CDN gratis
- **Contras:** Solo si ya usas Cloudflare
- **Link:** https://www.cloudflare.com/products/registrar/

#### 3. Google Domains
- **Precio:** Estándar
- **Pros:** Integración con Google Cloud, confiable
- **Contras:** UI básica
- **Link:** https://domains.google

#### 4. Porkbun
- **Precio:** Muy competitivo
- **Pros:** Barato, buenos deals
- **Contras:** Menos conocido
- **Link:** https://porkbun.com

---

## 💰 Presupuesto Estimado

### Fase 1: MVP (5 perfiles, 3 meses)

| Concepto | Mensual | Total 3 meses |
|----------|---------|---------------|
| **Hosting (Railway)** | $10 | $30 |
| **Dominio (.link)** | $1.67 | $5 (primer año) |
| **NFC Tags (5x)** | - | $20 (one-time) |
| **Cloudflare (CDN)** | $0 | $0 (gratis) |
| **Email (SendGrid)** | $0 | $0 (gratis hasta 100/día) |
| **Monitoring** | $0 | $0 (gratis tier) |
| **Total** | **~$12** | **~$55** |

### Fase 2: Producción (50-100 usuarios, por mes)

| Concepto | Costo |
|----------|-------|
| Hosting (Railway Standard) | $20 |
| Database (PostgreSQL) | Incluido |
| Storage (Cloudinary) | $0-10 |
| Domain | $1.67 |
| CDN (Cloudflare) | $0-20 |
| Email service | $15 |
| **Total** | **$37-67/mes** |

---

## 🚀 Plan de Deploy Recomendado

### Setup Inicial (Día 1)

**1. Comprar dominio:**
```
Ir a: namecheap.com
Buscar: smartprofile.link (ejemplo)
Comprar: $15-20/año
Configurar: WhoisGuard activado
```

**2. Configurar Railway:**
```bash
# Crear cuenta en railway.app
railway login

# Crear proyecto
railway init

# Conectar GitHub
railway link <your-github-repo>

# Agregar PostgreSQL
railway add postgresql

# Configurar variables
railway variables set FLASK_ENV=production
railway variables set SECRET_KEY=<random-key>

# Deploy
git push
```

**3. Conectar dominio a Railway:**
```
Railway Dashboard → Settings → Custom Domain
Agregar: smartprofile.link
Copiar CNAME record

Namecheap → Manage Domain → Advanced DNS
Agregar CNAME:
Host: @
Value: <railway-cname>
TTL: Automatic

Esperar 10-60 minutos para propagación
```

**4. Configurar Cloudflare (Opcional pero recomendado):**
```
1. Crear cuenta en cloudflare.com
2. Agregar sitio: smartprofile.link
3. Cambiar nameservers en Namecheap a Cloudflare
4. Esperar propagación (24-48hrs)
5. Activar:
   - SSL/TLS Full
   - Auto Minify (CSS, JS, HTML)
   - Brotli compression
   - Cache Level: Standard
```

---

## 🔐 Configuración de SSL/HTTPS

Railway y Render proveen SSL automático con Let's Encrypt.

**Verificar SSL:**
```bash
curl -I https://tu-dominio.link

# Debe mostrar:
# HTTP/2 200
# strict-transport-security: max-age=...
```

**Forzar HTTPS en Flask:**
```python
from flask_talisman import Talisman

if not app.debug:
    Talisman(app, content_security_policy=None)
```

---

## 📈 Monitoring y Analytics

### Uptime Monitoring (Gratis)

**1. UptimeRobot**
- **Precio:** Gratis hasta 50 monitores
- **Features:** 
  - Check cada 5 minutos
  - Email alerts
  - Status page público
- **Link:** https://uptimerobot.com

**2. Better Uptime**
- **Precio:** Gratis para 1 sitio
- **Features:**
  - Beautiful status pages
  - Incident management
- **Link:** https://betteruptime.com

### Error Tracking

**Sentry**
- **Precio:** Gratis hasta 5k events/mes
- **Setup:**
```bash
pip install sentry-sdk[flask]
```

```python
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration

sentry_sdk.init(
    dsn="your-sentry-dsn",
    integrations=[FlaskIntegration()],
    traces_sample_rate=1.0
)
```

---

## 🌍 CDN y Performance

### Cloudflare (Gratis) ⭐ **RECOMENDADO**

**Setup:**
1. Agregar sitio a Cloudflare
2. Cambiar nameservers
3. Activar features:
   - Auto Minify
   - Brotli
   - Rocket Loader (opcional)
   - Cache Level: Standard

**Performance improvements esperados:**
- 30-50% reducción en tiempo de carga
- 40-60% reducción en bandwidth
- Cache global en 200+ ciudades

---

## 🔄 CI/CD - Continuous Deployment

### GitHub Actions + Railway

```yaml
# .github/workflows/deploy.yml
name: Deploy to Railway

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Install Railway
        run: npm install -g @railway/cli
      
      - name: Deploy
        run: railway up
        env:
          RAILWAY_TOKEN: ${{ secrets.RAILWAY_TOKEN }}
```

**Setup:**
1. Generar Railway token en dashboard
2. Agregar a GitHub Secrets: `RAILWAY_TOKEN`
3. Commit `.github/workflows/deploy.yml`
4. Cada push a `main` → Auto deploy

---

## 📋 Checklist de Deploy

### Pre-Deploy
- [ ] Código testeado localmente
- [ ] Variables de entorno documentadas
- [ ] Database migrations preparadas
- [ ] `.gitignore` configurado (no commitear `.env`)
- [ ] `requirements.txt` actualizado
- [ ] `Procfile` creado
- [ ] `runtime.txt` creado

### Deploy
- [ ] Cuenta creada en Railway/Render
- [ ] Repositorio conectado
- [ ] Variables de entorno configuradas
- [ ] PostgreSQL provisionado
- [ ] Primera deploy exitosa
- [ ] SSL funcionando

### Post-Deploy
- [ ] Dominio apuntando correctamente
- [ ] SSL/HTTPS activo
- [ ] Database migrada
- [ ] Logs sin errores
- [ ] Monitoring configurado
- [ ] Backup strategy definida
- [ ] Documentación actualizada

---

## 🆘 Troubleshooting Común

### "Application Error" en Railway

**Causa:** Error en código o dependencias
**Solución:**
```bash
# Ver logs en tiempo real
railway logs

# Common issues:
# 1. Falta Procfile
echo "web: gunicorn app:app" > Procfile

# 2. Puerto incorrecto
# Railway provee PORT via env variable
port = int(os.getenv('PORT', 5000))
app.run(host='0.0.0.0', port=port)

# 3. Dependencias faltantes
pip freeze > requirements.txt
```

### Dominio no carga (ERR_NAME_NOT_RESOLVED)

**Causa:** DNS no propagado
**Solución:**
```bash
# Verificar propagación DNS
nslookup tu-dominio.link

# Esperar 10-60 minutos
# Probar en https://dnschecker.org/
```

### "This site can't provide a secure connection"

**Causa:** SSL no configurado
**Solución:**
- Railway/Render: SSL es automático, esperar unos minutos
- Verificar que el dominio esté correctamente apuntado
- Forzar HTTPS en app

---

## 💡 Tips Pro

1. **Usa Cloudflare desde el día 1**
   - CDN gratis
   - DDoS protection
   - Analytics

2. **Configura monitoring temprano**
   - UptimeRobot
   - Sentry
   - Saves horas de debugging

3. **Automatiza backups**
   - Railway: Backups automáticos
   - Extra: Script de backup a S3

4. **Usa environment variables**
   - NUNCA commitear secrets
   - Usa `.env` para local
   - Railway dashboard para producción

5. **Test en staging primero**
   - Crea branch `staging`
   - Deploy: main = prod, staging = test

---

## 📚 Recursos Adicionales

### Documentación
- **Railway:** https://docs.railway.app/
- **Render:** https://render.com/docs
- **Cloudflare:** https://developers.cloudflare.com/
- **Namecheap:** https://www.namecheap.com/support/

### Tutoriales
- Deploy Flask to Railway: https://railway.app/template/flask
- PostgreSQL con Flask: https://flask-sqlalchemy.palletsprojects.com/

### Comunidades
- Railway Discord: https://discord.gg/railway
- r/flask: Reddit Flask community
- Stack Overflow: [flask] [deployment] tags

---

## ✅ Recomendación Final

**Para MVP (próximas 2 semanas):**

```
✅ Hosting: Railway.app ($10/mes)
✅ Dominio: smartprofile.link ($15/año)
✅ CDN: Cloudflare (gratis)
✅ Monitoring: UptimeRobot (gratis)
✅ Errors: Sentry (gratis tier)

Total primer mes: ~$12
Total mensual después: ~$10
```

**Razones:**
- Setup en 1-2 horas
- Deploy automático
- SSL incluido
- PostgreSQL incluido
- Escala fácilmente cuando crezcas

**Próximo paso:**
1. Comprar `smartprofile.link` (o similar) en Namecheap
2. Crear cuenta en Railway
3. Seguir "Plan de Deploy Recomendado" arriba
4. ¡Listo para producción!

---

**Documento:** Hosting & Domain Guide v1.0  
**Fecha:** 2026-02-07  
**Próxima revisión:** Post-MVP deployment