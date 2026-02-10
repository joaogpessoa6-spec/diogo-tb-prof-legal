from flask import Flask
# 1. Cria a instância do aplicativo Flask
app=Flask(__name__)
#2. Defina a primeira rota para a URL base ('/')
#Quando alguém acessa a URL raiz, esta função é executada
@app.route('/')
def hello_world():
    return'<h1> Olá, Mundo Maravilhoso!</h1><p>Bem-vindo á sua primeira pagiana com Flask(Nice!!!)</p>'
#2. Define uma segunda rota que aceite um parametro na URL
# O <nome> na URL será passado como argumento para a função
@app.route('/ola/<nome>')
def ola_nome(nome):
     return f'<h1>Olá, {nome}!</h1>'
    #4. Execute o servidor de desenvolvimento
    # O código dentro deste bloco só roda quando você executa o arquivo diretamente
if __name__=='__main__':
        app.run(debug=True)
