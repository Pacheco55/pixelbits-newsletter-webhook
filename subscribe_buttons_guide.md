# 🔔 Botón de Suscripción para README.md

## Opción 1: Badge estilo GitHub (Recomendado para README.md)

```markdown
[![Suscríbete al Newsletter](https://img.shields.io/badge/📬_Newsletter-Suscríbete-FF6B00?style=for-the-badge&logo=gmail&logoColor=white)](https://dashboard.mailerlite.com/forms/FORM_ID/share)
```

## Opción 2: Badge alternativo con ícono

```markdown
[![Newsletter PIXELBITS](https://img.shields.io/badge/🚀_PIXELBITS-Newsletter-orange?style=flat-square&labelColor=black)](https://dashboard.mailerlite.com/forms/FORM_ID/share)
```

## Opción 3: Sección completa para README.md

```markdown
---

## 📬 ¿Te gustó este proyecto?

**Suscríbete al newsletter de PIXELBITS Studio** y recibe alertas cada vez que publico un nuevo proyecto:

[![Newsletter](https://img.shields.io/badge/Suscríbete_al_Newsletter-FF6B00?style=for-the-badge&logo=gmail)](https://dashboard.mailerlite.com/forms/FORM_ID/share)

Recibirás:
- 🚀 Notificaciones de nuevos proyectos
- 💻 Código fuente y explicaciones
- 🎯 Actualizaciones exclusivas

---
```

## Opción 4: HTML para proyectos web

```html
<!-- Botón de Suscripción PIXELBITS Newsletter -->
<div style="text-align: center; margin: 40px 0; padding: 30px; background: linear-gradient(135deg, #1f2937 0%, #111827 100%); border-radius: 12px; border-left: 5px solid #FF6B00;">
    <h3 style="color: #FF6B00; margin: 0 0 15px 0; font-size: 24px;">
        🚀 Suscríbete al Newsletter
    </h3>
    <p style="color: #8b949e; margin: 0 0 20px 0; font-size: 16px;">
        Recibe alertas de nuevos proyectos de PIXELBITS Studio
    </p>
    <a href="https://dashboard.mailerlite.com/forms/FORM_ID/share" 
       target="_blank"
       style="display: inline-block; background: linear-gradient(135deg, #FF6B00 0%, #FF8C00 100%); color: white; text-decoration: none; padding: 15px 40px; border-radius: 8px; font-weight: bold; font-size: 16px; box-shadow: 0 4px 15px rgba(255, 107, 0, 0.4);">
        📧 Suscribirme Ahora
    </a>
</div>
```

## Opción 5: Widget JavaScript embebido

```html
<!-- MailerLite Universal Widget -->
<script>
(function(w,d,e,u,f,l,n){w[f]=w[f]||function(){(w[f].q=w[f].q||[])
.push(arguments);},l=d.createElement(e),l.async=1,l.src=u,
n=d.getElementsByTagName(e)[0],n.parentNode.insertBefore(l,n);})
(window,document,'script','https://assets.mailerlite.com/js/universal.js','ml');
ml('account', 'TU_ACCOUNT_ID');
</script>

<!-- Formulario -->
<div class="ml-embedded" data-form="FORM_ID"></div>
```

## Opción 6: Formulario embebido simple (HTML/Python apps)

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Suscripción Newsletter PIXELBITS</title>
    <style>
        .newsletter-form {
            max-width: 500px;
            margin: 40px auto;
            padding: 30px;
            background: linear-gradient(135deg, #1f2937 0%, #111827 100%);
            border-radius: 12px;
            border-left: 5px solid #FF6B00;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        .newsletter-form h2 {
            color: #FF6B00;
            margin: 0 0 10px 0;
            font-size: 28px;
        }
        
        .newsletter-form p {
            color: #8b949e;
            margin: 0 0 25px 0;
            font-size: 16px;
        }
        
        .newsletter-form input[type="email"] {
            width: 100%;
            padding: 15px;
            font-size: 16px;
            border: 2px solid #30363d;
            border-radius: 8px;
            background-color: #0d1117;
            color: #c9d1d9;
            box-sizing: border-box;
            margin-bottom: 15px;
        }
        
        .newsletter-form input[type="email"]:focus {
            outline: none;
            border-color: #FF6B00;
        }
        
        .newsletter-form button {
            width: 100%;
            padding: 15px;
            font-size: 18px;
            font-weight: bold;
            color: white;
            background: linear-gradient(135deg, #FF6B00 0%, #FF8C00 100%);
            border: none;
            border-radius: 8px;
            cursor: pointer;
            box-shadow: 0 4px 15px rgba(255, 107, 0, 0.4);
            transition: transform 0.2s;
        }
        
        .newsletter-form button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(255, 107, 0, 0.6);
        }
        
        .newsletter-form .success {
            color: #3fb950;
            text-align: center;
            margin-top: 15px;
            display: none;
        }
    </style>
</head>
<body style="background-color: #0d1117;">
    
    <form class="newsletter-form" action="https://assets.mailerlite.com/jsonp/ACCOUNT_ID/forms/FORM_ID/subscribe" method="post" target="_blank">
        <h2>🚀 Newsletter PIXELBITS</h2>
        <p>Recibe notificaciones de nuevos proyectos en GitHub</p>
        
        <input type="email" 
               name="fields[email]" 
               placeholder="tu@email.com" 
               required 
               autocomplete="email">
        
        <button type="submit">
            📧 Suscribirme
        </button>
        
        <p class="success" id="success-message">
            ✅ ¡Gracias por suscribirte!
        </p>
    </form>
    
</body>
</html>
```

## 🔧 Instrucciones de uso:

1. **Obtener FORM_ID**: 
   - Ve a MailerLite Dashboard → Forms
   - Selecciona tu formulario
   - Copia el código embed o el ID

2. **Para README.md**: Usa las opciones 1, 2 o 3 (Markdown)

3. **Para proyectos web/Python**: Usa las opciones 4, 5 o 6 (HTML)

4. **Personalización**: Cambia colores (#FF6B00) según tu marca

---

## 📝 Ejemplo de uso en un proyecto Python con Flask:

```python
from flask import Flask, render_template_string

app = Flask(__name__)

NEWSLETTER_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Suscripción</title>
</head>
<body>
    <!-- Pega aquí la Opción 6 completa -->
</body>
</html>
"""

@app.route('/subscribe')
def subscribe():
    return render_template_string(NEWSLETTER_HTML)

if __name__ == '__main__':
    app.run(debug=True)
```

---

**Creado por:** PIXELBITS Studio  
**GitHub:** [@Pacheco55](https://github.com/Pacheco55)
