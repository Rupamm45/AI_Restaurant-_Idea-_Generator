import streamlit as st
import langchain_helper

st.set_page_config(
    page_title="2026 Resturant Generator",
    page_icon='🍉',
    layout="centered"
)

st.title("🍉 AI Resturant Idea Generator")
st.markdown("""
    Select a cuisine from the sidebar, and our AI will dream up a **unique resturants name** and a **signature menu** for you!
""")

st.sidebar.image("https://www.canva.com/templates/s/food-logo/",width=50)
st.sidebar.title("Choose")

cuisine = st.sidebar.selectbox(
    "Choose a cuisine",
    ("Indian","Mexican","Italian","Arabic","American","Japanese","French")
)

if cuisine:
    with st.spinner(f"Our AI chef is creating {cuisine} ideas..."):
        try:
            response = langchain_helper.generate_resturant_name_and_items(cuisine)
            st.divider()
            st.markdown(f"### Recommended Name: ")
            st.success(f"**{response['restaurant_name']}**")

            st.markdown(f"### Signature Menu: ")
            menu_items = response['menu_items'].split(",")

            for item in menu_items:
                st.write(f" {item.strip()}")
        except Exception as e:

            st.error("Something went wrong.Pls Check ypur api key")
            st.exception(e)
st.divider()                

