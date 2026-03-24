# 🚀 Guía Completa: Configurar Webhook de GitHub → MailerLite

## 📋 Índice
1. [Prerrequisitos](#prerrequisitos)
2. [Configuración de MailerLite](#configuración-de-mailerlite)
3. [Desplegar el Servidor Webhook](#desplegar-el-servidor-webhook)
4. [Configurar Webhook en GitHub](#configurar-webhook-en-github)
5. [Pruebas](#pruebas)
6. [Troubleshooting](#troubleshooting)

---

## 1. Prerrequisitos

### ✅ Lo que necesitas:
- [x] Cuenta de MailerLite (gratis)
- [x] Cuenta de GitHub
- [x] Servidor para hostear el webhook (Railway, Heroku, VPS, etc.)
- [x] Python 3.8+
- [x] Grupo creado: **🚀 PIXELBITS GitHub Projects Newsletter** (ID: 182851929351653079)

---

## 2. Configuración de MailerLite

### Paso 1: Obtener API Key

1. Ve a [MailerLite Dashboard](https://dashboard.mailerlite.com)
2. Navega a: **Settings** → **Integrations** → **API**
3. Copia tu **API Key** (empieza con `eyJ...`)
4. Guárdala en un lugar seguro

### Paso 2: Verificar Email de Remitente

1. Ve a **Settings** → **Domains**
2. Verifica que `studiospixelbits@gmail.com` esté verificado
3. Si no está, agrega y verifica el dominio

### Paso 3: Crear Formulario de Suscripción (Opcional)

```bash
# Ya creamos el grupo, ahora necesitas crear un formulario en el dashboard:
```

1. Ve a **Forms** → **Create Form**
2. Selecciona **Embedded** form
3. Asigna al grupo: **🚀 PIXELBITS GitHub Projects Newsletter**
4. Diseña el formulario (puedes usar el template que te di)
5. Copia el **Form ID** para los botones de suscripción

---

## 3. Desplegar el Servidor Webhook

### Opción A: Railway (Recomendado - Gratis y fácil)

#### Paso 1: Preparar el proyecto

```bash
# Crear estructura del proyecto
mkdir pixelbits-github-newsletter
cd pixelbits-github-newsletter

# Copiar archivos
# - github_webhook_server.py
# - github_newsletter_template.html
```

#### Paso 2: Crear archivos necesarios

**requirements.txt:**
```txt
Flask==3.0.0
requests==2.31.0
gunicorn==21.2.0
```

**Procfile:**
```
web: gunicorn github_webhook_server:app
```

**railway.json:**
```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "gunicorn github_webhook_server:app --bind 0.0.0.0:$PORT",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

#### Paso 3: Editar configuración en github_webhook_server.py

```python
# Reemplaza estas líneas al inicio del archivo:
MAILERLITE_API_KEY = "TU_API_KEY_AQUI"  # La que copiaste del paso 2.1
MAILERLITE_GROUP_ID = "182851929351653079"  # Ya está correcto
SENDER_EMAIL = "studiospixelbits@gmail.com"  # Ya está correcto
SENDER_NAME = "PIXELBITS Studio"
```

#### Paso 4: Subir a GitHub

```bash
git init
git add .
git commit -m "Initial commit - PIXELBITS GitHub Newsletter Webhook"
git branch -M main
git remote add origin https://github.com/Pacheco55/pixelbits-newsletter-webhook.git
git push -u origin main
```

#### Paso 5: Desplegar en Railway

1. Ve a [Railway.app](https://railway.app)
2. Click en **New Project** → **Deploy from GitHub repo**
3. Selecciona el repositorio que acabas de crear
4. Railway detectará automáticamente Python y desplegará
5. Ve a **Settings** → **Networking** → **Generate Domain**
6. Copia la URL (ej: `https://pixelbits-newsletter.railway.app`)

---

### Opción B: Heroku

```bash
# Instalar Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# Login
heroku login

# Crear app
heroku create pixelbits-newsletter

# Configurar variables de entorno
heroku config:set MAILERLITE_API_KEY=tu_api_key
heroku config:set MAILERLITE_GROUP_ID=182851929351653079

# Deploy
git push heroku main

# Ver logs
heroku logs --tail
```

---

### Opción C: VPS/Servidor Propio (Fedora/Ubuntu)

```bash
# SSH a tu servidor
ssh user@tu-servidor.com

# Instalar dependencias
sudo dnf install python3 python3-pip nginx  # Fedora
# o
sudo apt install python3 python3-pip nginx  # Ubuntu

# Clonar proyecto
git clone https://github.com/Pacheco55/pixelbits-newsletter-webhook.git
cd pixelbits-newsletter-webhook

# Crear entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Editar configuración
nano github_webhook_server.py
# Agregar tu API_KEY

# Crear servicio systemd
sudo nano /etc/systemd/system/pixelbits-newsletter.service
```

**Contenido del servicio:**
```ini
[Unit]
Description=PIXELBITS GitHub Newsletter Webhook
After=network.target

[Service]
User=tu-usuario
WorkingDirectory=/home/tu-usuario/pixelbits-newsletter-webhook
Environment="PATH=/home/tu-usuario/pixelbits-newsletter-webhook/venv/bin"
ExecStart=/home/tu-usuario/pixelbits-newsletter-webhook/venv/bin/gunicorn github_webhook_server:app --bind 0.0.0.0:5000

[Install]
WantedBy=multi-user.target
```

```bash
# Habilitar y arrancar servicio
sudo systemctl daemon-reload
sudo systemctl enable pixelbits-newsletter
sudo systemctl start pixelbits-newsletter

# Configurar Nginx como proxy reverso
sudo nano /etc/nginx/conf.d/pixelbits-newsletter.conf
```

**Configuración Nginx:**
```nginx
server {
    listen 80;
    server_name tu-dominio.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

```bash
# Reiniciar Nginx
sudo systemctl restart nginx

# Configurar firewall (Fedora)
sudo firewall-cmd --permanent --add-service=http
sudo firewall-cmd --reload
```

---

## 4. Configurar Webhook en GitHub

### Para repositorios individuales:

1. Ve a tu repositorio en GitHub
2. **Settings** → **Webhooks** → **Add webhook**
3. Configuración:
   - **Payload URL**: `https://tu-servidor.com/webhook/github`
   - **Content type**: `application/json`
   - **Secret**: (opcional, pero recomendado para seguridad)
   - **Which events?**: Selecciona:
     - ✅ Repositories (creación)
     - ✅ Pushes
   - ✅ Active
4. Click **Add webhook**

### Para toda tu organización/cuenta:

1. Ve a tu **Perfil** → **Settings** → **Developer settings**
2. **Webhooks** → **Add webhook**
3. Misma configuración que arriba
4. Se aplicará a TODOS tus repositorios

---

## 5. Pruebas

### Probar manualmente el servidor:

```bash
# Verificar que el servidor esté corriendo
curl https://tu-servidor.com/health

# Debería devolver:
# {"status": "healthy", "service": "PIXELBITS GitHub Newsletter"}
```

### Probar con un repositorio nuevo:

```bash
# Crear un nuevo repositorio de prueba
mkdir test-repo
cd test-repo
git init
echo "# Test Repo" > README.md
git add .
git commit -m "Initial commit"

# Crear repo en GitHub y hacer push
gh repo create test-newsletter --public
git push -u origin main
```

**Resultado esperado:**
- El webhook se dispara
- El servidor procesa el evento
- Se crea y envía el newsletter
- Los suscriptores reciben el email

### Ver logs:

**Railway:**
```bash
# En el dashboard de Railway, ve a "Logs"
```

**Heroku:**
```bash
heroku logs --tail
```

**VPS:**
```bash
sudo journalctl -u pixelbits-newsletter -f
```

---

## 6. Troubleshooting

### ❌ Error: "Failed to send newsletter"

**Causa posible:** API Key incorrecta

**Solución:**
```bash
# Verificar que tu API key sea correcta
# Debe empezar con "eyJ..."
```

### ❌ Error: "Email not verified"

**Solución:**
1. Ve a MailerLite → Settings → Domains
2. Verifica tu email/dominio

### ❌ Webhook no se dispara

**Solución:**
```bash
# 1. Verificar que el servidor esté accesible públicamente
curl https://tu-servidor.com/health

# 2. Ver logs de GitHub webhook
# GitHub → Settings → Webhooks → Recent Deliveries

# 3. Verificar que los eventos estén seleccionados correctamente
```

### ❌ Newsletter se envía pero sin README

**Causa:** API de GitHub rate limit o README no existe

**Solución:**
```python
# El código ya maneja esto, pero asegúrate de tener README.md en tu repo
```

### ❌ Formato del email se ve mal

**Solución:**
- Verifica que MailerLite acepte HTML completo
- Prueba con un cliente de email diferente
- Algunos emails (Gmail) pueden cachear versiones antiguas

---

## 🎯 Flujo Completo del Sistema

```
1. Creas nuevo repositorio en GitHub
   ↓
2. GitHub dispara webhook → tu servidor
   ↓
3. Servidor recibe evento y extrae datos del repo
   ↓
4. Servidor obtiene README.md desde GitHub API
   ↓
5. Servidor convierte README a HTML bonito
   ↓
6. Servidor reemplaza variables en template
   ↓
7. Servidor crea campaña en MailerLite
   ↓
8. MailerLite envía email a todos los suscriptores del grupo
   ↓
9. ✅ Suscriptores reciben notificación visual del nuevo proyecto
```

---

## 📊 Monitoreo y Mantenimiento

### Ver estadísticas en MailerLite:

1. Dashboard → Campaigns
2. Selecciona una campaña enviada
3. Ver: Opens, Clicks, Bounces, Unsubscribes

### Agregar más suscriptores:

```bash
# Manualmente desde el dashboard de MailerLite
# O usando el formulario embebido en tus proyectos
```

### Actualizar el template:

1. Edita `github_newsletter_template.html`
2. Git push
3. El servidor se actualizará automáticamente (Railway/Heroku)
4. O reinicia el servicio (VPS): `sudo systemctl restart pixelbits-newsletter`

---

## 🔐 Seguridad (Recomendaciones)

### 1. Agregar validación de secret en el webhook:

```python
import hmac
import hashlib

WEBHOOK_SECRET = "tu-secret-aqui"

@app.route('/webhook/github', methods=['POST'])
def github_webhook():
    signature = request.headers.get('X-Hub-Signature-256')
    
    if signature:
        mac = hmac.new(
            WEBHOOK_SECRET.encode(),
            msg=request.data,
            digestmod=hashlib.sha256
        )
        expected = f'sha256={mac.hexdigest()}'
        
        if not hmac.compare_digest(signature, expected):
            return jsonify({"error": "Invalid signature"}), 401
    
    # ... resto del código
```

### 2. Rate limiting:

```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/webhook/github', methods=['POST'])
@limiter.limit("10 per minute")
def github_webhook():
    # ... código
```

### 3. Variables de entorno:

```python
import os

MAILERLITE_API_KEY = os.getenv('MAILERLITE_API_KEY')
WEBHOOK_SECRET = os.getenv('WEBHOOK_SECRET')
```

---

## ✅ Checklist Final

- [ ] API Key de MailerLite configurada
- [ ] Email verificado en MailerLite
- [ ] Servidor webhook desplegado y accesible
- [ ] Webhook configurado en GitHub
- [ ] Probado con un repositorio de prueba
- [ ] Newsletter recibido correctamente
- [ ] Botones de suscripción agregados a READMEs
- [ ] Monitoreo configurado

---

**🎉 ¡Listo! Tu sistema de newsletter automático está funcionando.**

Cada vez que crees un nuevo repositorio o hagas push a la rama principal, tus suscriptores recibirán automáticamente un hermoso email con toda la información del proyecto.

---

**Creado por:** PIXELBITS Studio  
**GitHub:** [@Pacheco55](https://github.com/Pacheco55)  
**Contacto:** studiospixelbits@gmail.com
