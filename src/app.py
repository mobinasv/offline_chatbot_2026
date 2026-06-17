import streamlit as st
import utils

model = 'qwen2.5-coder:7b'

st.title('OFFLINE CHATBOT PROJECT')
st.caption(':llama: you can ask your qoustion offline')

if 'massages' not in st.session_state:
    st.session_state['massages']=[{'role':'assistant',
                                  'content': 'how can i help you?'}]
    


for msg in st.session_state['massages']:
    st.chat_message(msg['role']).write(msg['content'])


prompt = st.chat_input('ASK YOUR QOUSTION ?')

if prompt:

    if 'password' in prompt:
        st.chat_message('ai').write('i can not answer to this qoustion type')
    else:
        prompt2 ='explan youe anwer with several example'+prompt


    st.chat_message('user').write(prompt)
    st.session_state['massages'].append({'role':'user',
                                       'content':prompt})
    with st.spinner('generate response....'):
        result = utils.cal_ollama_model(model,prompt2)

    st.chat_message('assistant').write(result)
    st.session_state['massages'].append({'role':'assistant','content':result})