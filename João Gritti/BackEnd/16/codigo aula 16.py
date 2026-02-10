import streamlit as st
#---1.Exibição de Titulos e textos---
st.title('Menu Primeiro App Streamlit')
st.write('Olá Digite seu nome e clique em "Saudar" para ver a mágia.')

#---2. Criação de Windgets Interativos---

#st.text_input cria uma caixa de texto e armazena o valor digitado na variável'nome'
nome=st.text_input('Qual é o seu nome?', 'Visitante')

#st.button cria um botão. Ele retorna True se foi clicado, False caso contrario.
if st.button('Saudar'):
    # O código dentro deste 'if' será executado APENAS quando o botão for clicado

    if nome  and nome!='Visitante':
        st_success('Olá,{nome}! Seja muito bem-vindo(a) ao Streamlit')
    else:
        st_waming('Por favor, digite um nome válido.')
    
    #---3.Demostração de um Slider---
    #Adicionando outro widget para mostrar a relatividade automatica
    st.subheader('inDemonstração de Realidade:')
    idaede= st.slider('Selecione sua idade:', 0, 100, 25)
    #Este texto é atualizado automaticamente sempre que voce move o slider!
    st.info(f'Sua idade selecionada é: {idade}anos.')