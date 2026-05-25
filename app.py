from flask import Flask, request, render_template, jsonify
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__, static_folder='static', static_url_path='/static')

@app.route("/web/email", methods=["GET", "POST"])
def email():
    if request.method=="POST":
        asunto = request.form["asunto"]
        email = request.form["email"]
        mensaje = request.form["mensaje"]

        try:
            servidor = smtplib.SMTP("smtp.gmail.com", 587)
            servidor.starttls()
            servidor.login("pixdiego74@gmail.com", "sgwf boyr wodc qnqc")

            msg = MIMEText(f"Asunto: {asunto}\nMensaje: {mensaje}")
            msg["From"] = "pixdiego74@gmail.com"
            msg["To"] = email
            msg["subject"] = asunto

            servidor.sendmail("pixdiego74@gmail.com", email, msg.as_string())
            servidor.quit()
            
            # Cambiar esto: devolver HTML con enlace para volver
            return """
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <style>
                    body {
                        font-family: Arial, sans-serif;
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        min-height: 100vh;
                        display: flex;
                        justify-content: center;
                        align-items: center;
                        margin: 0;
                    }
                    .mensaje {
                        background: white;
                        padding: 40px;
                        border-radius: 20px;
                        text-align: center;
                        max-width: 400px;
                        animation: fadeIn 0.5s ease-out;
                    }
                    @keyframes fadeIn {
                        from { opacity: 0; transform: scale(0.9); }
                        to { opacity: 1; transform: scale(1); }
                    }
                    h1 { color: #28a745; margin-bottom: 20px; }
                    a {
                        display: inline-block;
                        margin-top: 20px;
                        padding: 10px 20px;
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        color: white;
                        text-decoration: none;
                        border-radius: 8px;
                    }
                </style>
            </head>
            <body>
                <div class="mensaje">
                    <h1>✅ Mensaje enviado!</h1>
                    <p>Tu correo ha sido enviado exitosamente.</p>
                    <a href="/web/email">📧 Enviar otro correo</a>
                </div>
                <script>
                    // Redirigir automáticamente después de 3 segundos
                    setTimeout(() => {
                        window.location.href = '/web/email';
                    }, 3000);
                </script>
            </body>
            </html>
            """
        except Exception as e:
            return f"""
            <!DOCTYPE html>
            <html>
            <head>
                <style>
                    body {{ font-family: Arial; background: #f8d7da; display: flex; justify-content: center; align-items: center; min-height: 100vh; }}
                    .error {{ background: white; padding: 40px; border-radius: 20px; text-align: center; }}
                    h1 {{ color: #dc3545; }}
                </style>
            </head>
            <body>
                <div class="error">
                    <h1>❌ Error</h1>
                    <p>{str(e)}</p>
                    <a href="/web/email">← Volver</a>
                </div>
            </body>
            </html>
            """
    else:
        return render_template("email.html")

@app.route("/static/<path:filename>")
def static_files(filename):
    return send_from_directory("static", filename)

if __name__ == '__main__':
    app.run(debug=True)