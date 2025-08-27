import streamlit as st

st.set_page_config(page_title="Atendimento Escola", page_icon="👍")
st.title("Atendimento Virtual- Escola")

if "messages" not in st.session_state:
    st.session_state.messages = [] 
    
faq = {
    "Qual é o horário de atendimento?": "Nosso horário de atendimento é de segunda a sexta-feira, das 8h às 18h.", 
    "Como faço para me matricular?": "Para se matricular, acesse nosso site e preencha o formulário de inscrição, ou venha até a secretaria da escola.",
    "Quais cursos vocês oferecem?": "Oferecemos cursos de ensino fundamental, médio e extracurriculares de idiomas e tecnologia.",
    "Qual é o valor da mensalidade?": "O valor da mensalidade varia conforme o curso. Por favor, consulte nosso site ou entre em contato com a secretaria para mais detalhes.",
    "Onde a ecola está localizados?": "Estamos localizados na Rua das Flores, 123, Centro.",
    "Falar com atendente": "Você pode falar diretamente com um atendente pelo whatsApp clicando no botão abaixo",
    
}

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        
pergunta = st.chat_input("Digite sua pergunta ou escolha uma das opções abaixo:")   

for key in faq.keys():
    if st.button(key):
        pergunta = key
        
if pergunta:
    resposta = faq.get(pergunta, "Desculpe, não tenho uma resposta para isso no momento.")
    
    st.session_state.messages.append({"role": "user", "content": pergunta})
    st.session_state.messages.append({"role": "assistant", "content": resposta})
    
    with st.chat_message("user"):
        st.markdown(pergunta)
    with st.chat_message("assistant"):
        st.markdown(resposta)
        
    if pergunta == "Falar com atendente":
        whatsapp_url = "https://wa.me/5561982885767"
        st.markdown(f"[Clique aqui para falar via WhatsApp]({whatsapp_url})")  
                   