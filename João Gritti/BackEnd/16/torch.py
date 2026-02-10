import os

import requests
# A URL aponta para a postagem de ID na API de exemplo
url='https://jsonplaceholder.typicode.com/posts/10'
# A função request.get() envia a requisição e retorna um objto de resposta
response=requests.get(url)
if response.status_code == 200:
    # A função.json()converte a resposta para um dicionario Python
    post=response.json()
    print("--Dados da postagem --")
    for key, value in post.items():
        print(f"ID do Usuario: {post['userId']}")
        print(f"ID da Postagem: {post['id']}")
        print(f"Titulo: {post['title']}")
        print(f"Corpo: {post['body']}")
        #caso a requisição não seja bem-sucedida, imprima o código de erro
        print(f"Erro ao buscar os dados. Código de status:{response.status_code}")