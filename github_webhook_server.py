#!/usr/bin/env python3
"""
PIXELBITS GitHub to MailerLite Newsletter Automation
Webhook receiver que convierte push events de GitHub en emails hermosos
"""

from flask import Flask, request, jsonify
import requests
import os
import re
from datetime import datetime

app = Flask(__name__)

# Configuración - CAMBIAR ESTOS VALORES
MAILERLITE_API_KEY = "TU_API_KEY_DE_MAILERLITE"  # Obtener de: https://dashboard.mailerlite.com/integrations/api
MAILERLITE_GROUP_ID = "182851929351653079"  # El grupo que acabamos de crear
SENDER_EMAIL = "studiospixelbits@gmail.com"  # Email verificado en MailerLite
SENDER_NAME = "PIXELBITS Studio"

def format_readme_to_html(readme_content):
    """Convierte markdown básico a HTML para email"""
    if not readme_content:
        return "<p style='color: #8b949e;'>No hay README disponible.</p>"
    
    # Escapar HTML
    content = readme_content.replace('<', '&lt;').replace('>', '&gt;')
    
    # Convertir headers
    content = re.sub(r'^### (.+)$', r'<h4 style="color: #FF8C00; margin: 15px 0 10px 0;">\1</h4>', content, flags=re.MULTILINE)
    content = re.sub(r'^## (.+)$', r'<h3 style="color: #FF6B00; margin: 20px 0 10px 0;">\1</h3>', content, flags=re.MULTILINE)
    content = re.sub(r'^# (.+)$', r'<h2 style="color: #FF6B00; margin: 25px 0 15px 0;">\1</h2>', content, flags=re.MULTILINE)
    
    # Convertir listas
    content = re.sub(r'^\* (.+)$', r'<li style="margin: 5px 0; color: #c9d1d9;">\1</li>', content, flags=re.MULTILINE)
    content = re.sub(r'^- (.+)$', r'<li style="margin: 5px 0; color: #c9d1d9;">\1</li>', content, flags=re.MULTILINE)
    
    # Envolver listas en <ul>
    content = re.sub(r'(<li.*?</li>\n)+', r'<ul style="margin: 10px 0; padding-left: 20px;">\g<0></ul>', content, flags=re.MULTILINE)
    
    # Convertir código inline
    content = re.sub(r'`([^`]+)`', r'<code style="background-color: #21262d; color: #79c0ff; padding: 2px 6px; border-radius: 3px; font-family: monospace;">\1</code>', content)
    
    # Convertir bloques de código
    content = re.sub(
        r'```(\w+)?\n(.*?)```',
        r'<pre style="background-color: #21262d; color: #c9d1d9; padding: 15px; border-radius: 6px; overflow-x: auto; border-left: 3px solid #FF6B00;"><code>\2</code></pre>',
        content,
        flags=re.DOTALL
    )
    
    # Convertir negrita
    content = re.sub(r'\*\*(.+?)\*\*', r'<strong style="color: #FF8C00;">\1</strong>', content)
    
    # Convertir cursiva
    content = re.sub(r'\*(.+?)\*', r'<em style="color: #a5d6ff;">\1</em>', content)
    
    # Convertir links
    content = re.sub(
        r'\[([^\]]+)\]\(([^\)]+)\)',
        r'<a href="\2" style="color: #58a6ff; text-decoration: none; border-bottom: 1px solid #58a6ff;">\1</a>',
        content
    )
    
    # Convertir párrafos
    paragraphs = content.split('\n\n')
    content = ''.join([f'<p style="margin: 12px 0; color: #c9d1d9; line-height: 1.6;">{p}</p>' for p in paragraphs if p.strip()])
    
    return content

def get_repo_readme(repo_full_name):
    """Obtiene el contenido del README.md desde GitHub"""
    try:
        url = f"https://api.github.com/repos/{repo_full_name}/readme"
        headers = {"Accept": "application/vnd.github.v3.raw"}
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            return response.text
        return None
    except Exception as e:
        print(f"Error obteniendo README: {e}")
        return None

def send_newsletter(repo_data):
    """Envía el newsletter via MailerLite API"""
    try:
        # Obtener README
        readme_content = get_repo_readme(repo_data['full_name'])
        readme_html = format_readme_to_html(readme_content)
        
        # Leer template
        with open('github_newsletter_template.html', 'r', encoding='utf-8') as f:
            email_template = f.read()
        
        # Reemplazar variables
        email_html = email_template.replace('{{REPO_NAME}}', repo_data['name'])
        email_html = email_html.replace('{{REPO_DESCRIPTION}}', repo_data.get('description', 'Sin descripción'))
        email_html = email_html.replace('{{STARS}}', str(repo_data.get('stargazers_count', 0)))
        email_html = email_html.replace('{{FORKS}}', str(repo_data.get('forks_count', 0)))
        email_html = email_html.replace('{{LANGUAGE}}', repo_data.get('language', 'N/A'))
        email_html = email_html.replace('{{ISSUES}}', str(repo_data.get('open_issues_count', 0)))
        email_html = email_html.replace('{{README_CONTENT}}', readme_html)
        email_html = email_html.replace('{{REPO_URL}}', repo_data['html_url'])
        email_html = email_html.replace('{{CLONE_URL}}', repo_data['clone_url'])
        
        # Crear campaña en MailerLite
        campaign_data = {
            "name": f"🚀 Nuevo Proyecto: {repo_data['name']}",
            "type": "regular",
            "emails": [{
                "subject": f"🚀 Nuevo proyecto PIXELBITS: {repo_data['name']} | {repo_data.get('language', 'Código')}",
                "from_name": SENDER_NAME,
                "from": SENDER_EMAIL,
                "content": email_html
            }]
        }
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {MAILERLITE_API_KEY}"
        }
        
        # Crear campaña
        response = requests.post(
            "https://connect.mailerlite.com/api/campaigns",
            json=campaign_data,
            headers=headers
        )
        
        if response.status_code in [200, 201]:
            campaign_id = response.json()['data']['id']
            print(f"✅ Campaña creada: {campaign_id}")
            
            # Programar envío al grupo
            schedule_data = {
                "delivery": "instant",
                "recipients": {
                    "groups": [MAILERLITE_GROUP_ID]
                }
            }
            
            schedule_response = requests.post(
                f"https://connect.mailerlite.com/api/campaigns/{campaign_id}/schedule",
                json=schedule_data,
                headers=headers
            )
            
            if schedule_response.status_code in [200, 201]:
                print(f"✅ Newsletter enviado para: {repo_data['name']}")
                return True
            else:
                print(f"❌ Error programando: {schedule_response.text}")
                return False
        else:
            print(f"❌ Error creando campaña: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error en send_newsletter: {e}")
        return False

@app.route('/webhook/github', methods=['POST'])
def github_webhook():
    """Endpoint que recibe webhooks de GitHub"""
    try:
        event_type = request.headers.get('X-GitHub-Event')
        payload = request.json
        
        # Solo procesar eventos de creación de repositorio
        if event_type == 'repository' and payload.get('action') == 'created':
            repo_data = payload['repository']
            
            print(f"📦 Nuevo repositorio detectado: {repo_data['name']}")
            
            # Enviar newsletter
            if send_newsletter(repo_data):
                return jsonify({"status": "success", "message": "Newsletter sent!"}), 200
            else:
                return jsonify({"status": "error", "message": "Failed to send"}), 500
        
        # También detectar pushes a nuevas ramas principales
        elif event_type == 'push' and payload.get('created'):
            repo_data = payload['repository']
            ref = payload.get('ref', '')
            
            # Solo enviar si es la rama principal
            if 'main' in ref or 'master' in ref:
                print(f"🚀 Push a rama principal en: {repo_data['name']}")
                
                if send_newsletter(repo_data):
                    return jsonify({"status": "success", "message": "Newsletter sent!"}), 200
        
        return jsonify({"status": "ignored", "event": event_type}), 200
        
    except Exception as e:
        print(f"❌ Error en webhook: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Endpoint de verificación"""
    return jsonify({"status": "healthy", "service": "PIXELBITS GitHub Newsletter"}), 200

if __name__ == '__main__':
    print("🚀 PIXELBITS GitHub Newsletter Service")
    print(f"📧 Enviando a grupo: {MAILERLITE_GROUP_ID}")
    print("🌐 Webhook endpoint: /webhook/github")
    app.run(host='0.0.0.0', port=5000, debug=True)
