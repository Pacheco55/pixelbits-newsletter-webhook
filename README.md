[README.md](https://github.com/user-attachments/files/26226647/README.md)
# 🚀 PIXELBITS GitHub Newsletter Automation

Sistema automatizado que envía newsletters hermosos cada vez que creas un nuevo proyecto en GitHub.

![PIXELBITS](https://img.shields.io/badge/PIXELBITS-Studio-FF6B00?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-green?style=for-the-badge&logo=flask)
![MailerLite](https://img.shields.io/badge/MailerLite-API-orange?style=for-the-badge)

## ✨ Características

- 📧 **Newsletter automático** al crear repositorios
- 🎨 **Diseño ultra-visual** estilo GitHub Dark
- 📝 **README.md incluido** convertido a HTML
- 🏷️ **Badges dinámicos** (stars, forks, lenguaje, issues)
- 🔗 **Botones de acción** (ver repo, clonar)
- 📊 **Estadísticas del proyecto** en tiempo real

## 📦 Contenido del Proyecto

```
pixelbits-github-newsletter/
├── github_webhook_server.py       # Servidor Flask que recibe webhooks
├── github_newsletter_template.html # Template HTML del email
├── SETUP_GUIDE.md                 # Guía completa de configuración
├── subscribe_buttons_guide.md     # Guías para botones de suscripción
├── requirements.txt               # Dependencias Python
├── Procfile                       # Configuración Heroku
├── railway.json                   # Configuración Railway
├── .env.example                   # Variables de entorno
└── README.md                      # Este archivo
```

## 🚀 Inicio Rápido

### 1. Clonar el repositorio

```bash
git clone https://github.com/Pacheco55/pixelbits-github-newsletter.git
cd pixelbits-github-newsletter
```

### 2. Configurar variables de entorno

```bash
cp .env.example .env
nano .env
```

Edita y agrega tu **API Key de MailerLite**:
```env
MAILERLITE_API_KEY=eyJ...
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar localmente

```bash
python github_webhook_server.py
```

El servidor estará disponible en: `http://localhost:5000`

## 🌐 Desplegar en Producción

### Opción 1: Railway (Recomendado)

[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/new/template)

1. Haz fork de este repo
2. Conecta con Railway
3. Configura `MAILERLITE_API_KEY` en variables de entorno
4. ¡Listo!

### Opción 2: Heroku

```bash
heroku create pixelbits-newsletter
heroku config:set MAILERLITE_API_KEY=tu_api_key
git push heroku main
```

### Opción 3: VPS

Ver [SETUP_GUIDE.md](SETUP_GUIDE.md) para instrucciones detalladas.

## 🔧 Configurar Webhook en GitHub

1. Ve a **Settings** → **Webhooks** → **Add webhook**
2. **Payload URL**: `https://tu-servidor.com/webhook/github`
3. **Content type**: `application/json`
4. **Events**: Repositories, Pushes
5. **Active**: ✅
6. **Add webhook**

## 📬 Agregar Botones de Suscripción

### En README.md:

```markdown
[![Newsletter](https://img.shields.io/badge/Newsletter-Suscríbete-FF6B00?style=for-the-badge&logo=gmail)](https://dashboard.mailerlite.com/forms/FORM_ID/share)
```

Ver [subscribe_buttons_guide.md](subscribe_buttons_guide.md) para más opciones.

## 🧪 Probar el Sistema

### Verificar que el servidor esté corriendo:

```bash
curl https://tu-servidor.com/health
```

Respuesta esperada:
```json
{
  "status": "healthy",
  "service": "PIXELBITS GitHub Newsletter"
}
```

### Crear un repositorio de prueba:

```bash
mkdir test-newsletter
cd test-newsletter
echo "# Test Project" > README.md
git init
git add .
git commit -m "Initial commit"
gh repo create test-newsletter --public
git push -u origin main
```

✅ **Resultado**: Los suscriptores reciben el newsletter automáticamente.

## 📊 Ver Estadísticas

1. Ve a [MailerLite Dashboard](https://dashboard.mailerlite.com)
2. **Campaigns** → Selecciona tu campaña
3. Ver: Opens, Clicks, Bounces, etc.

## 🛠️ Estructura del Email

El newsletter incluye:

1. **Banner principal** con alerta visual
2. **Información del repositorio**:
   - Nombre del proyecto
   - Descripción
   - Lenguaje principal
3. **Estadísticas en tiempo real**:
   - ⭐ Stars
   - 🔀 Forks
   - 🐛 Issues
   - 💻 Lenguaje
4. **README.md formateado** con syntax highlighting
5. **Botones de acción**:
   - Ver en GitHub
   - Clonar proyecto
6. **Footer** con links y unsubscribe

## 🎨 Vista Previa del Email

![Preview](https://via.placeholder.com/650x800/0d1117/FF6B00?text=Newsletter+Preview)

## 🔐 Seguridad

### Validación de Webhook (Recomendado):

```python
# Configurar en GitHub webhook
WEBHOOK_SECRET = "tu-secret-seguro"

# Validar firma en cada request
signature = request.headers.get('X-Hub-Signature-256')
# Verificar HMAC...
```

Ver [SETUP_GUIDE.md](SETUP_GUIDE.md) sección de seguridad.

## 📝 Personalización

### Cambiar colores del template:

Edita `github_newsletter_template.html`:

```css
/* Color primario */
#FF6B00 → #TU_COLOR

/* Gradientes */
linear-gradient(135deg, #FF6B00 0%, #FF8C00 100%)
```

### Modificar contenido del email:

Edita las variables en `github_webhook_server.py`:

```python
email_html = email_html.replace('{{VARIABLE}}', valor)
```

## 🐛 Troubleshooting

### Newsletter no se envía:

1. Verificar API Key: `MAILERLITE_API_KEY`
2. Email verificado en MailerLite
3. Ver logs del servidor

### Webhook no se dispara:

1. Verificar URL pública accesible
2. Ver "Recent Deliveries" en GitHub webhook
3. Eventos correctamente seleccionados

Ver [SETUP_GUIDE.md](SETUP_GUIDE.md) para más soluciones.

## 📚 Documentación Adicional

- [SETUP_GUIDE.md](SETUP_GUIDE.md) - Guía completa de instalación y configuración
- [subscribe_buttons_guide.md](subscribe_buttons_guide.md) - Botones para suscripciones
- [MailerLite API Docs](https://developers.mailerlite.com/)
- [GitHub Webhooks Docs](https://docs.github.com/webhooks)

## 🤝 Contribuir

¡Las contribuciones son bienvenidas!

1. Fork el proyecto
2. Crea una rama: `git checkout -b feature/AmazingFeature`
3. Commit: `git commit -m 'Add AmazingFeature'`
4. Push: `git push origin feature/AmazingFeature`
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver [LICENSE](LICENSE) para más detalles.

## 👤 Autor

**Julio César Pacheco Rojas (PIXELBITS Studio)**

- GitHub: [@Pacheco55](https://github.com/Pacheco55)
- Email: studiospixelbits@gmail.com
- Universidad: Politécnica de Tecámac (8vo semestre)

## 🙏 Agradecimientos

- MailerLite por su excelente API
- GitHub por los webhooks
- Comunidad open source

---

## 📬 ¿Te gustó este proyecto?

**Suscríbete al newsletter** y recibe alertas de nuevos proyectos:

[![Newsletter](https://img.shields.io/badge/📧_Newsletter-Suscríbete-FF6B00?style=for-the-badge)](https://dashboard.mailerlite.com/forms/FORM_ID/share)

---

**⭐ Si te sirvió este proyecto, dale una estrella en GitHub!**

Made with ❤️ by PIXELBITS Studio
