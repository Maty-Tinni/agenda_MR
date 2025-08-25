from flask import Flask, render_template, request
from typing import Any, Optional
from acceso_db import AccesoDB
from constante import ADB
import pymysql as db
from pymysql.cursors import DictCursor

app = Flask(__name__)

accesoDB = AccesoDB("127.0.0.1","root", "", "agenda")

@app.route("/")
def home():
    return render_template("index.html", titulo="Formulario")

@app.route("/nuevo", methods=['POST'])
def nuevo_contacto():
    nom = request.form['nombre']
    mail = request.form['mail']
    tel = request.form['telefono']
    ig = request.form['ig']
    accesoDB.crear("agenda", {"nombre":nom, "mail":mail,"numero":tel,"ig":ig})
    return render_template("index.html", titulo="Formulario", nuevo=True)

@app.route("/buscar", methods=['POST'])
def buscar_contacto():
    big = request.form['ig']
    resultado=accesoDB.obtener("agenda", ["nombre","mail","numero", "ig"],filtro=("ig", big))
    if resultado:
        contacto = resultado[0]
        return render_template("index.html", titulo="Formulario", nombrebuscar=contacto)
    else:
        return render_template("index.html", titulo="Formulario", nombrebuscar=None, no_encontrado=True)

if __name__ == "__main__":
    app.run()
