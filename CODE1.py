import streamlit as st
from googletrans import Translator, LANGUAGES
# import mysql.connector

translator = Translator()
# try:
#      con=mysql.connector.connect(
#      host="localhost",
#      port=3306,
#      user="root",
#      password="GM28@hps",
#      database="practice2"
#      )
#      cursor=con.cursor()
# except mysql.connector.Error as err:
#      st.error(f"database connection failed: {err}")
#      st.stop()



st.title("Multi-Language Translator")
language_map = {name.title(): code for code, name in LANGUAGES.items()}
language_names = sorted(language_map.keys())

text = st.text_area("Enter text to translate")
selected_lang = st.selectbox("Select target language", language_names)
lang_code = language_map[selected_lang]
if st.button("Translate"):
    if text.strip():
        result = translator.translate(text, dest=lang_code)
        st.success(f"Translation in {selected_lang}:")
        st.write(result.text)
    else:
        st.warning("please enter words")
#         cursor.execute("""insert into translation(original_text,translated_text,language_code,language_name)
#                        values(%s,%s,%s,%s),"""(text,translator,lang_code,lang_code,selected_lang))
#         con.commit()
#         st.info("saved to database")
# else:
#     st.warning("please enter some varthai")