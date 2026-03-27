from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/mensagem')
def mensagem():
    return "Servidor funcionando!"

@app.route('/dados', methods=['POST'])
def dados():
    nome = request.form.get('nome')
    idade = request.form.get('idade')
    curso = request.form.get('curso')
    return f"Olá, meu nome é {nome}, tenho {idade} anos e faço {curso}! ja mandei."

if __name__ == '__main__':
    app.run(debug=True)
