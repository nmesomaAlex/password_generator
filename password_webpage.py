import streamlit as st

from password_core import password_generator

st.set_page_config(page_title="Password Generator", page_icon="🔐")

st.title("Password Generator")
st.write("Generate strong password using secure randomness")

with st.sidebar:
    st.header("Password Generator settings")
    length = st.slider("Password length", min_value=4, max_value=15, value=12)

    uppercase = st.checkbox("Include uppercase", value=True)
    lowercase = st.checkbox("Include lowercase", value=True)
    digits = st.checkbox("Include digits", value=True)
    symbols = st.checkbox("Include symbols", value=True)
    must_include = st.checkbox("Must include at least one of each selected type", value=True)

col1, col2 = st.columns(2)
with col1:
    generate = st.checkbox("Generate password")
with col2:
    show =st.checkbox("Show password")

if generate:
    try:
        password = password_generator(
            length=length,
            is_uppercase=uppercase,
            is_lowercase=lowercase,
            is_digit=digits,
            is_symbol=symbols,
            must_include_selected=must_include,
        )

        st.success("Password generated")

        if show:
            st.code(password, language="text")
        else:
            st.code("." * len(password), language="text")

        st.text("Copy password")

    except ValueError as e:
        st.error(str(e))

st.divider()