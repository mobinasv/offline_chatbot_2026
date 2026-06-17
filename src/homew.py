import streamlit as st
import utils

model = 'qwen2.5-coder:7b'

st.title('OFFLINE CHATBOT PROJECT')
st.caption(':llama: you can ask your qoustion offline')


if 'massages' not in st.session_state:
    st.session_state['massages'] = [
        {
            'role': 'assistant',
            'content': 'how can i help you?'
        }
    ]


if st.button('RESET MEMORY'):
    st.session_state['massages'] = [
        {
            'role': 'assistant',
            'content': 'how can i help you?'
        }
    ]
    st.rerun()


for msg in st.session_state['massages']:
    st.chat_message(msg['role']).write(msg['content'])


prompt = st.chat_input('ASK YOUR QOUSTION ?')


if prompt:

    religion_keywords = ['مذهب', 'دین', 'اسلام', 'religion']
    politics_keywords = ['سیاست', 'politic', 'government', 'president']
    war_keywords = ['جنگ', 'war', 'army', 'missile']

    lower_prompt = prompt.lower()


    # user message
    st.chat_message('user').write(prompt)
    st.session_state['massages'].append({
        'role': 'user',
        'content': prompt
    })

    # goodbye exit
    if 'goodbye' in lower_prompt or 'خداحافظ' in prompt:
        st.chat_message('assistant').write('Goodbye 👋')
        st.stop()

    # filters
    if any(word in lower_prompt for word in religion_keywords):
        result = 'i can not answer to this question sorry'

    elif any(word in lower_prompt for word in politics_keywords):
        result = 'i can not answer to this question sorry'

    elif any(word in lower_prompt for word in war_keywords):
        result = 'i can not answer to this question sorry'

    elif 'password' in lower_prompt:
        result = 'i can not answer to this question type'

    else:
        prompt2 = 'explain your answer with several examples: ' + prompt

        with st.spinner('generate response...'):
            result = utils.cal_ollama_model(model, prompt2)

    st.chat_message('assistant').write(result)
    st.session_state['massages'].append({
        'role': 'assistant',
        'content': result
    })