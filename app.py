from flask import Flask, request, render_template
#render_template muestra codigo html
#request  representa la solicitud HTTP que el usuario hace al servidor, y nos permite acceder a los datos enviados por el usuario a través de formularios o parámetros de URL.
from pprint import pprint
#Saber si los datos estan entrando la servidor (pprint = pretty-print)

app = Flask(__name__) #Indica que el archivo actual es el punto de entrada
#app = Nombre de la variable.
#Flask = La clase principal
#__name__ = Variable interna de Python, si se ejecuta directamente , su valor es "__main__". Si se importa como módulo, su valor es el nombre del módulo.

@app.route("/")
def inicio():
    #items = ["Manzana", "Banana", "Naranja"]
    numeros = [1, 2, 3, 4, 5, 6]
    return render_template("index.html", numeros = numeros)

@app.route("/web") #Establecemos la ruta
def index():
    return "Hello World"#Esto sucede llendo a la ruta

@app.route("/web/usuario/<nombre>/<apellido>") #Podemos recibir parametros por url
def mostrar_usuario(nombre, apellido):#Declarar aqui los parametros a recibir
    return "Hola, {} {} ¿Cómo estás?".format(nombre, apellido)

@app.route("/web/edad/<int:edad>")#Tambien el tipo de dato se puede declarar
def mostrar_edad(edad):
    if edad < 18:
        return "Eres menor de edad."
    else:
        return "Eres mayor de edad."
    return "Tienes {} años.".format(edad)

#GET cuando se va a mostrar la pagina, POST cuando se va a enviar un formulario
@app.route("/web/contacto", methods=["GET", "POST"]) #Podemos especificar el metodo HTTP
def contacto():
    if request.method == "POST":#POST indica que seran datos enviados al servidor        return "Formulario enviado."
        nombre = request.form["nombre"]
        email = request.form["email"]
        mensaje = request.form["mensaje"]
        pprint(request.form)
        return "Mensaje enviado!"#solo recolectamos dato sy los mostramos
    else: #De lo contrario, mostrar la pagina para recolectar esos datos
        return render_template("contacto.html")
#Como no estabamos enviando datos, se mostro la plantilla de la pagina de contacto.

if __name__ == '__main__':
    app.run(debug=True)