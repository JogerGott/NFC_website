# 📱 GUÍA DE IMPLEMENTACIÓN NFC - NTAG215

## Introducción a NTAG215

NTAG215 es un chip NFC de NXP Semiconductors, ideal para aplicaciones de marketing, identificación y perfiles digitales.

### Especificaciones Técnicas

| Característica | Detalle |
|----------------|---------|
| **Estándar** | ISO/IEC 14443 Type A |
| **Frecuencia** | 13.56 MHz |
| **Memoria total** | 540 bytes |
| **Memoria usuario** | 504 bytes útiles |
| **Páginas** | 135 páginas de 4 bytes |
| **UID** | 7 bytes (único, no modificable) |
| **Velocidad** | 106 kbit/s |
| **Rango lectura** | 1-10 cm (depende del dispositivo) |
| **Ciclos escritura** | 100,000 mínimo |
| **Retención datos** | 10 años mínimo |
| **Anti-colisión** | Sí (múltiples tags simultáneos) |
| **Protección** | Password protect, lock bits |

---

## Estructura de Memoria NTAG215

```
┌────────────────────────────────────────────────────────┐
│ Página  │ Bytes  │ Contenido                           │
├────────────────────────────────────────────────────────┤
│ 0-3     │ 16     │ Encabezado (UID, checksums)        │
│ 4-129   │ 504    │ Memoria de usuario (DATOS)         │
│ 130     │ 4      │ Dynamic Lock Bytes                 │
│ 131     │ 4      │ RFUI (Reserved)                    │
│ 132     │ 4      │ CFG 0 (Configuración)              │
│ 133     │ 4      │ CFG 1 (Configuración)              │
│ 134     │ 4      │ PWD (Password - 4 bytes)           │
└────────────────────────────────────────────────────────┘

Páginas 4-129 = 504 bytes útiles para tu URL y datos
```

### Estructura del UID (7 bytes)

El UID es **único** y **NO modificable** - funciona como "serial number" del chip.

```
Ejemplo UID: 04 E1 2A 3B 5C 6D 80

04       = Manufacturer ID (NXP)
E1 2A... = Número único del chip
80       = Checksum
```

**Importante:** Este UID es lo que usaremos como identificador en nuestra base de datos.

---

## Formatos de Datos NFC

NTAG215 soporta varios formatos de datos. Para nuestro proyecto usaremos **NDEF (NFC Data Exchange Format)**.

### NDEF - NFC Data Exchange Format

NDEF es el estándar para almacenar datos en tags NFC. Permite almacenar URLs, texto, contactos, etc.

#### Estructura NDEF para URL

```
┌─────────────────────────────────────────────────────┐
│ Byte │ Hex  │ Descripción                          │
├─────────────────────────────────────────────────────┤
│ 0    │ 03   │ NDEF Message (TNF)                   │
│ 1    │ XX   │ Longitud del payload                 │
│ 2    │ D1   │ Record header (well-known)           │
│ 3    │ 01   │ Type length                          │
│ 4    │ XX   │ Payload length                       │
│ 5    │ 55   │ Type: URI ('U')                      │
│ 6    │ 04   │ URI prefix: https://                 │
│ 7+   │ ...  │ URL (texto ASCII)                    │
│ N    │ FE   │ Terminador NDEF                      │
└─────────────────────────────────────────────────────┘

Prefijos URI comunes:
0x00 = (sin prefijo)
0x01 = http://www.
0x02 = https://www.
0x03 = http://
0x04 = https://
```

#### Ejemplo Real: Codificación de URL

**URL a escribir:** `https://smartprofile.link/tag/04E12A3B5C6D80`

**Sin prefijo (más bytes):**
```
03 2F D1 01 2B 55 00 68 74 74 70 73 3A 2F 2F 73
6D 61 72 74 70 72 6F 66 69 6C 65 2E 6C 69 6E 6B
2F 74 61 67 2F 30 34 45 31 32 41 33 42 35 43 36
44 38 30 FE
```

**Con prefijo 0x04 (https://) - RECOMENDADO:**
```
03 24 D1 01 20 55 04 73 6D 61 72 74 70 72 6F 66
69 6C 65 2E 6C 69 6E 6B 2F 74 61 67 2F 30 34 45
31 32 41 33 42 35 43 36 44 38 30 FE
```

**Ahorro:** 8 bytes usando prefijo (de "https://" = 8 caracteres)

---

## Optimización de URLs para NFC

### Estrategia de URLs Cortas

**Objetivo:** Minimizar bytes usados en el chip para maximizar espacio y velocidad.

#### Opción 1: URL con UID del chip
```
https://domain.com/t/04E12A3B5C6D80
                     └─ UID del chip (14 chars)
Total: ~35 caracteres
```

**Ventajas:**
- ✅ No requiere base de datos previa
- ✅ El UID es único por chip
- ✅ Simple de implementar

**Desventajas:**
- ❌ URL más larga
- ❌ Menos friendly

#### Opción 2: URL con ID corto generado
```
https://domain.com/t/a1b2c3
                     └─ ID corto (6 chars)
Total: ~29 caracteres
```

**Ventajas:**
- ✅ URL más corta
- ✅ Más estético
- ✅ Personalizable

**Desventajas:**
- ❌ Requiere mapeo en BD
- ❌ Riesgo de colisión (resolver con base36/62)

#### Opción 3: Dominio corto + ruta corta (RECOMENDADO)
```
https://smp.link/a1b2
         └─ Dominio corto
                  └─ ID mínimo (4 chars)
Total: ~21 caracteres
```

**Ventajas:**
- ✅ Mínimo uso de memoria
- ✅ Rápido de escanear
- ✅ Professional

**Estrategia recomendada:**
1. Comprar dominio corto: `.link`, `.me`, `.to`
2. Usar IDs cortos base62: `[a-zA-Z0-9]` = 62^4 = 14.7M combinaciones
3. Mapear en backend a perfiles

---

## Herramientas para Programar NFC Tags

### Apps Móviles

#### 1. NFC Tools (Recomendado) ⭐
- **Plataforma:** Android, iOS
- **Precio:** Gratis (funciones básicas)
- **Funciones:**
  - Leer tags
  - Escribir URLs, texto, contactos
  - Proteger con contraseña
  - Bloquear tags
  - Copiar tags
  
**Pasos para escribir URL:**
1. Abrir NFC Tools
2. Ir a "Write" tab
3. Seleccionar "Add a record"
4. Elegir "URL/URI"
5. Ingresar: `https://tudominio.com/tag/04E12A3B5C6D80`
6. Acercar tag NFC
7. Presionar "Write"

#### 2. NXP TagWriter
- **Plataforma:** Android, iOS
- **Precio:** Gratis
- **Funciones:** Similar a NFC Tools, de NXP oficial

#### 3. NFC TagInfo (Solo lectura)
- **Plataforma:** Android
- **Precio:** Gratis
- **Función:** Leer y analizar tags en detalle (muy útil para debugging)

### Hardware

#### Smartphones Compatibles
**Android:** Mayoría de dispositivos desde Android 4.4+
- Samsung Galaxy (S6+, Note 5+, A series)
- Google Pixel (todos los modelos)
- OnePlus, Xiaomi, Huawei (la mayoría)

**iOS:** iPhone 7+ con iOS 11+
- iPhone XR, XS, 11, 12, 13, 14, 15, 16 (todos)
- iPhone 7, 8, X (lectura en background desde iOS 11)

**Cómo verificar NFC:**
- Android: Settings → Connected devices → Connection preferences → NFC
- iOS: Settings → General → NFC (o buscar "NFC" en settings)

#### Lectores/Escritores NFC USB (Opcional)
Para desarrollo en PC:

- **ACR122U** (~$30 USD)
  - Estándar de facto
  - Compatible con libnfc
  - USB tipo A

- **PN532 Module** (~$10 USD)
  - Para Arduino/Raspberry Pi
  - Más económico
  - Requiere soldadura/cables

---

## Flujo de Programación de Tags

### Proceso Paso a Paso

```
┌─────────────────────────────────────────────────┐
│ PASO 1: PLANIFICACIÓN                           │
│ • Definir cuántos tags necesitas                │
│ • Decidir formato de URL                        │
│ • Preparar lista de IDs/UIDs                    │
└─────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────┐
│ PASO 2: REGISTRAR TAGS EN BD                    │
│ • Leer UID de cada tag (con NFC TagInfo)        │
│ • Insertar en tabla nfc_tags                    │
│   - tag_uid: "04E12A3B5C6D80"                   │
│   - user_id: NULL (sin asignar aún)             │
│   - is_active: TRUE                             │
└─────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────┐
│ PASO 3: ESCRIBIR URLs EN TAGS                   │
│ • Usar NFC Tools                                │
│ • Formato: https://domain.com/tag/{UID}         │
│ • Verificar escritura correcta                  │
└─────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────┐
│ PASO 4: ASOCIAR TAG CON USUARIO                 │
│ • Panel admin: asignar tag a usuario            │
│ • UPDATE nfc_tags SET user_id = X               │
│   WHERE tag_uid = "04E12A3B5C6D80"              │
└─────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────┐
│ PASO 5: PROTEGER TAG (Opcional)                 │
│ • Bloquear escritura para evitar modificación   │
│ • Solo si el tag es definitivo                  │
└─────────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────────┐
│ PASO 6: TESTING                                 │
│ • Escanear tag con smartphone                   │
│ • Verificar redirección correcta                │
│ • Verificar analytics                           │
└─────────────────────────────────────────────────┘
```

---

## Script de Registro Masivo de Tags

### Python Script para Registrar Tags

```python
#!/usr/bin/env python3
"""
Script para registrar múltiples tags NFC en la base de datos
Uso: python register_tags.py tags.csv
"""

import csv
import sqlite3
from datetime import datetime

def register_tags_from_csv(csv_file, db_path='instance/linkpage.db'):
    """
    Registra tags desde archivo CSV
    
    Formato CSV:
    tag_uid,tag_type,description
    04E12A3B5C6D80,bracelet,Pulsera azul usuario 1
    045F7C8D9E2A10,card,Tarjeta negra usuario 2
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                cursor.execute('''
                    INSERT INTO nfc_tags (tag_uid, tag_type, description, created_at)
                    VALUES (?, ?, ?, ?)
                ''', (
                    row['tag_uid'].strip().upper(),
                    row['tag_type'].strip(),
                    row.get('description', '').strip(),
                    datetime.utcnow()
                ))
                print(f"✓ Registrado: {row['tag_uid']}")
            except sqlite3.IntegrityError:
                print(f"✗ Ya existe: {row['tag_uid']}")
            except Exception as e:
                print(f"✗ Error: {row['tag_uid']} - {str(e)}")
    
    conn.commit()
    conn.close()
    print(f"\n✓ Proceso completado")

if __name__ == '__main__':
    import sys
    if len(sys.argv) < 2:
        print("Uso: python register_tags.py tags.csv")
        sys.exit(1)
    
    register_tags_from_csv(sys.argv[1])
```

### Ejemplo tags.csv

```csv
tag_uid,tag_type,description
04E12A3B5C6D80,bracelet,Pulsera silicona azul - Usuario piloto 1
045F7C8D9E2A10,bracelet,Pulsera silicona roja - Usuario piloto 2
04A1B2C3D4E5F6,card,Tarjeta PVC negra - Usuario piloto 3
047890ABCDEF12,bracelet,Pulsera silicona verde - Usuario piloto 4
04234567890ABC,card,Tarjeta PVC blanca - Usuario piloto 5
```

---

## Seguridad NFC

### Protección contra Clonación

**Problema:** NTAG215 no tiene UID anti-clonación nativo

**Soluciones:**

#### 1. Validación por Backend ✅
```python
@app.route('/tag/<tag_uid>')
def tag_redirect(tag_uid):
    # Verificar que el tag esté registrado
    tag = NFCTag.query.filter_by(tag_uid=tag_uid, is_active=True).first()
    
    if not tag:
        app.logger.warning(f'Intento de acceso con tag no registrado: {tag_uid}')
        abort(404)
    
    # Log para detectar uso sospechoso
    if tag.last_scanned:
        time_diff = datetime.utcnow() - tag.last_scanned
        if time_diff.total_seconds() < 5:  # 2 escaneos en 5 segundos
            app.logger.warning(f'Escaneos rápidos sospechosos: {tag_uid}')
    
    tag.increment_scan()
    return redirect(f'/p/{tag.user.unique_id}')
```

#### 2. Bloqueo de Escritura
Una vez configurado el tag, bloquear para evitar modificación:
- En NFC Tools: Write → Options → Lock tag
- **⚠️ Irreversible**: solo hacer cuando estés 100% seguro

#### 3. Protección con Password (Opcional)
NTAG215 permite proteger escritura con password de 4 bytes:
- Evita modificación accidental
- Se puede leer sin password
- Password puede ser recuperado/crackeado (no es cifrado fuerte)

### Detección de Tags Clonados

```python
# Tabla para tracking sospechoso
class SecurityEvent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tag_uid = db.Column(db.String(50))
    event_type = db.Column(db.String(50))  # 'rapid_scan', 'geo_jump'
    details = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

# Función de detección
def detect_suspicious_activity(tag, ip_address):
    """Detecta patrones sospechosos de uso"""
    
    # 1. Escaneos muy rápidos (< 5 segundos)
    recent_scans = Analytics.query.filter(
        Analytics.tag_id == tag.id,
        Analytics.timestamp > datetime.utcnow() - timedelta(seconds=5)
    ).count()
    
    if recent_scans > 3:
        log_security_event(tag.tag_uid, 'rapid_scan', 
                          f'{recent_scans} scans in 5 seconds')
    
    # 2. Saltos geográficos imposibles
    # (requiere geolocalización por IP)
    last_location = get_last_scan_location(tag.id)
    current_location = geolocate_ip(ip_address)
    
    if last_location and current_location:
        distance = calculate_distance(last_location, current_location)
        time_diff = get_time_since_last_scan(tag.id)
        
        # Si la distancia es > 100km y el tiempo < 1 hora
        if distance > 100 and time_diff < 3600:
            log_security_event(tag.tag_uid, 'geo_jump',
                              f'{distance}km in {time_diff}s')
```

---

## Troubleshooting Común

### Problema 1: Tag No Se Lee

**Posibles causas:**
- ❌ NFC deshabilitado en el teléfono
- ❌ Funda/case metálica interfiriendo
- ❌ Tag dañado
- ❌ Distancia incorrecta (debe ser < 5cm)

**Soluciones:**
1. Verificar NFC activado: Settings → NFC
2. Quitar funda del teléfono
3. Probar con otro teléfono
4. Usar NFC TagInfo para verificar que el tag responde

### Problema 2: Tag Se Lee Pero No Abre URL

**Posibles causas:**
- ❌ URL mal formateada
- ❌ Falta el prefijo `https://`
- ❌ NDEF mal codificado

**Soluciones:**
1. Usar NFC TagInfo para ver el contenido exacto del tag
2. Re-escribir la URL con NFC Tools
3. Verificar que la URL sea válida en un browser manual

### Problema 3: URL Abre Pero Da 404

**Posibles causas:**
- ❌ Tag UID no registrado en BD
- ❌ Servidor caído
- ❌ Ruta incorrecta en backend

**Soluciones:**
1. Verificar en BD: `SELECT * FROM nfc_tags WHERE tag_uid = '...'`
2. Verificar logs del servidor
3. Probar la URL directamente en browser

### Problema 4: Tag Funciona Solo Primera Vez

**Posibles causas:**
- ❌ Bug en código de incremento de contador
- ❌ Tag bloqueado accidentalmente
- ❌ Cache del browser

**Soluciones:**
1. Limpiar cache del browser
2. Verificar logs de analytics
3. Usar modo incógnito para testing

---

## Mejores Prácticas

### ✅ DO's (Hacer)

1. **Siempre usar HTTPS**
   - iOS requiere HTTPS para abrir URLs automáticamente
   - Mayor seguridad

2. **Usar URLs cortas**
   - Ahorra espacio en el chip
   - Más rápido de codificar/decodificar

3. **Incluir UID del chip en la URL**
   - Permite tracking individual
   - Facilita debugging

4. **Testear con múltiples dispositivos**
   - iOS y Android se comportan diferente
   - Diferentes versiones de OS

5. **Tener backup de los UIDs**
   - Mantener CSV con todos los tags registrados
   - Facilita recuperación ante pérdida de BD

6. **Usar tags de calidad**
   - Chips genuinos NXP
   - Pulseras/tarjetas duraderas

### ❌ DON'Ts (No hacer)

1. **No bloquear tags durante desarrollo**
   - Esperar a estar 100% seguro
   - Una vez bloqueado, no se puede cambiar

2. **No usar HTTP (sin S)**
   - iOS no abre automáticamente
   - Inseguro

3. **No escribir datos sensibles en el tag**
   - Todo en el tag es legible públicamente
   - Nombres de usuario, emails, etc. solo en backend

4. **No confiar solo en el UID para seguridad**
   - UID puede ser leído por cualquiera
   - Siempre validar en backend

5. **No usar el mismo password para todos los tags**
   - Si proteges con password, usa uno diferente por tag

---

## Casos de Uso Adicionales

### Más Allá de Perfiles

1. **Event Check-in**
   - Tag en badge de evento
   - Registro automático de asistencia
   - Tracking de sesiones

2. **Product Authentication**
   - Tag en producto físico
   - Verificación de autenticidad
   - Historia del producto

3. **Business Cards 2.0**
   - Tag en tarjeta de presentación
   - vCard automático
   - Link a portfolio

4. **Location-Based Content**
   - Tag en museo/exhibición
   - Info adicional al escanear
   - Audio guías

5. **Loyalty Programs**
   - Tag en tarjeta de cliente
   - Puntos automáticos
   - Ofertas personalizadas

---

## Recursos Adicionales

### Documentación Oficial
- **NTAG215 Datasheet:** https://www.nxp.com/docs/en/data-sheet/NTAG213_215_216.pdf
- **NFC Forum Specs:** https://nfc-forum.org/our-work/specifications-and-application-documents/
- **Android NFC Guide:** https://developer.android.com/guide/topics/connectivity/nfc
- **Apple Core NFC:** https://developer.apple.com/documentation/corenfc

### Comunidades
- **Reddit:** r/NFC, r/RFID
- **Stack Overflow:** [nfc] tag
- **NFC Forum:** Comunidad oficial

### Proveedores de Tags (Confiables)
- **TagsForDroid** - Europa
- **Smartrac** - Global
- **GoToTags** - USA
- **Alibaba/AliExpress** - Económico (verificar reviews)

---

## Checklist de Implementación

### Antes de Comprar Tags
- [ ] Definir cantidad necesaria
- [ ] Decidir formato (pulsera, tarjeta, sticker)
- [ ] Verificar que sean NTAG215 genuinos
- [ ] Confirmar compatibilidad con tu app móvil

### Durante Configuración
- [ ] Leer y documentar UID de cada tag
- [ ] Registrar tags en base de datos
- [ ] Escribir URLs correctamente
- [ ] Verificar lectura con múltiples dispositivos
- [ ] Probar flujo completo (scan → redirect → profile)

### Antes de Deployment
- [ ] Todos los tags funcionando
- [ ] Backend preparado para rutas NFC
- [ ] Analytics funcionando
- [ ] Sistema de seguridad activo
- [ ] Documentación para usuarios

### Post-Deployment
- [ ] Monitorear escaneos
- [ ] Detectar anomalías
- [ ] Recopilar feedback
- [ ] Iterar y mejorar

---

**Documento:** Guía NFC v1.0  
**Fecha:** 2026-02-07  
**Próxima revisión:** Post primeras 100 implementaciones