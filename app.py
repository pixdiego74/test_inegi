from flask import Flask, request, render_template
import smtplib #Interfaz de bajo nivel que nos har apoder enviar correo electronico usando el protocolo smtp
from email.mime.text import MIMEText #Este modulo permite crear objetos MIME, reprensentar el contenido de un correo electronico

app = Flask(__name__)

@app.route("/web/email", methods=["GET", "POST"])
def email():
    if request.method=="POST":
        asunto = request.form["asunto"]
        email = request.form["email"]
        mensaje = request.form["mensaje"]

        #sgwf boyr wodc qnqc
        servidor = smtplib.SMTP("smtp.gmail.com", 587)#Configruacion del servidor de correo, smtp es que servidor de correo debemos utilizar(inicilaza una conexion con el servidor oficial de correo saliente de gmail a traves de Python), 587 es el puerto de correos de gmail. Esta configurado para enviar correos de manera cifrada utilizando el protocolo TLS.
        #Establecer una conexion segura
        servidor.starttls()
        #Que email va a enviar los emails
        servidor.login("pixdiego74@gmail.com", "sgwf boyr wodc qnqc")

        msg = MIMEText(f"Asunto: {asunto}\nMensaje: {mensaje}") #f-string = mensaje formateado, nos permite poner dentro variables, expresiones o resultados de operaciones directamente dentro de los mensajes.

        #Armar los encabezados
        msg["From"] = "pixdiego74@gmail.com"
        msg["To"] = email
        msg["subject"] = email

        #Enviar
        servidor.sendmail("pixdiego74@gmail.com", email, msg.as_string())

        #Cerrar sesion del servidor
        servidor.quit()
        return "Mensaje de email enviado!!"
    else:
        return render_template("email.html")

if __name__ == '__main__':
    app.run(debug=True)