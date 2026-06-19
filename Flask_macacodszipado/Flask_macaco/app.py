from flask import Flask, render_template, request, redirect
import psycopg2
import random
numero = random.randint(300,700)
numero2 = random.randint(300,700)
url = f"https://www.placemonkeys.com/{numero}/{numero2}"
imagem = url

BASE_URL = 'https://www.placemonkeys.com/'
app = Flask(__name__)

def ligar_banco():
    banco = psycopg2.connect(
        host="localhost",
        dbname="monkeyAPI",
        user="postgres",
        password="senai",
        port="5432"
    )
    return banco
@app.route('/')
def home():
    return render_template('index.html', Titulo = "API Imagens")

@app.route('/cadastro')
def cadastro():
    numero = random.randint(300, 700)
    numero2 = random.randint(300, 700)
    imagem = f"https://www.placemonkeys.com/{numero}/{numero2}"

    return render_template(
        'cadastro.html',
        Titulo="API Imagens - Cadastro",
        imagem=imagem
    )


@app.route('/galeria')
def galeria():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("""SELECT * FROM imagemmacaco""")
    dados = cursor.fetchall()
    banco.close()
    return render_template('galeria.html', Titulo = "API Imagens - Galeria", imagens = dados)


@app.route('/criar', methods = ['POST'])
def criar():
    descricao = request.form['descricao']
    url = request.form['url']
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("""INSERT INTO imagemmacaco
                   (descricao, url) VALUES (%s,%s)""",
                   (descricao, url))
    banco.commit()
    banco.close()
    return redirect('/galeria')

@app.route('/excluir/<int:id>')
def excluir(id):
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("""DELETE FROM imagemmacaco WHERE id = %s""",(id,))
    banco.commit()
    return redirect('/galeria')



if __name__ == '__main__':
    app.run()

