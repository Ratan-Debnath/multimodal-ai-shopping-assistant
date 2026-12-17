
import os
import tempfile

import streamlit as st

from shopping_agent import agent, describe_product_image


# ---------------------------------------------------------------------------
# Page configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="AI Shopping Assistant",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 AI Shopping Assistant")
st.caption(
    "Upload a product image or describe what you need. "
    "I'll identify, search, rate, and recommend products."
)


# ---------------------------------------------------------------------------
# Chat state — initialize BEFORE sidebar
# ---------------------------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------------------------------------------------------------------
# Helper: invoke shopping agent
# ---------------------------------------------------------------------------
def run_shopping_agent(prompt):
    conversation = st.session_state.messages + [
        {"role": "user", "content": prompt}
    ]

    result = agent.invoke({"messages": conversation})

    return result["messages"][-1].content


# ---------------------------------------------------------------------------
# Helper: process product image through vision agent first
# ---------------------------------------------------------------------------
def process_product_image(uploaded_file):

    image_path = None

    try:
        suffix = os.path.splitext(uploaded_file.name)[1] or ".png"

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=suffix
        ) as tmp:
            tmp.write(uploaded_file.getvalue())
            image_path = tmp.name

        # STEP 1: Vision agent analyzes the uploaded image
        with st.spinner("🔍 Vision agent is identifying your product..."):

            image_description = describe_product_image(image_path)

        # STEP 2: Pass the vision result to the shopping agent
        prompt = f"""
        The user uploaded a product image.

        Here is the product identification from the vision agent:

        {image_description}

        Your task:
        1. Search the store database for matching or similar products.
        2. Compare product names, categories and descriptions.
        3. Check organic status only when supported by the catalog.
        4. Retrieve ratings and review counts for matching products.
        5. Recommend the most relevant products.
        6. Include product prices and product IDs.

        Do not ask the user to describe the uploaded image again.
        If the image does not provide enough information to identify
        a product, explain what could not be identified.
        """

        with st.spinner("🛍️ Shopping agent is searching the catalog..."):
            response = run_shopping_agent(prompt)

        # Store friendly chat history, not the temporary image path
        st.session_state.messages.append({
            "role": "user",
            "content": f"I uploaded a product image: {uploaded_file.name}"
        })

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        return response

    finally:
        # STEP 3: Clean up temporary image
        if image_path and os.path.exists(image_path):
            os.remove(image_path)


# ---------------------------------------------------------------------------
# Sidebar — shop by image
# ---------------------------------------------------------------------------
with st.sidebar:

    st.header("📸 Shop by Image")

    st.caption(
        "Upload a product photo. Our vision agent identifies it "
        "and our shopping agent finds similar products."
    )

    uploaded_file = st.file_uploader(
        "Upload product image",
        type=["jpg", "jpeg", "png", "webp"],
        key="product_image"
    )

    if uploaded_file:
        st.image(
            uploaded_file,
            caption="Uploaded product",
            use_container_width=True
        )

        if st.button(
            "Find similar products",
            use_container_width=True
        ):

            try:
                with st.chat_message("user"):
                    st.markdown(
                        f"Searching by image: **{uploaded_file.name}**"
                    )

                with st.chat_message("assistant"):
                    response = process_product_image(uploaded_file)
                    st.markdown(
                        response.replace("$", r"\$")
                    )

            except Exception as e:
                st.error("Image processing failed")
                st.exception(e)


# ---------------------------------------------------------------------------
# Render chat history
# ---------------------------------------------------------------------------
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        if msg["role"] == "user":
            st.markdown(msg["content"])
        else:
            st.markdown(msg["content"].replace("$", r"\$"))


# ---------------------------------------------------------------------------
# Normal text chat
# ---------------------------------------------------------------------------
if prompt := st.chat_input(
    "e.g. Find organic honey under $15 with a 4+ rating"
):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("🤖 Shopping agent is thinking..."):

            try:
                response = run_shopping_agent(prompt)

                st.markdown(
                    response.replace("$", r"\$")
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as e:
                st.error(f"Shopping agent error: {str(e)}")
