from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    nome = None
    sobrenome = None
    lista = ["Carro", "casa", "pessoa", "livro", "celular"]
    if request.method == "POST":
        nome = request.form.get("nome")
        sobrenome = request.form.get("sobrenome")
        
    return render_template("index.html", nome=nome, sobrenome=sobrenome, lista=lista)
@app.route("/senai")
def senai():
    return render_template("senai.html")

if __name__ == "__main__":
    app.run(debug=True)
