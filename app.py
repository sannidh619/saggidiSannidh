import streamlit as st

st.set_page_config(
    page_title="Support Chatbot",
    page_icon="💬",
    layout="wide"
)

st.title("💬 MiniStore Support Chatbot")

# -------------------------
# Product Knowledge Base
# -------------------------
products = {
    "wireless headphones": "Wireless Headphones cost ₹2499 and include noise cancellation.",
    "smart watch": "Smart Watch costs ₹3999 and includes fitness tracking.",
    "running shoes": "Running Shoes cost ₹2999 and are ideal for workouts.",
    "laptop backpack": "Laptop Backpack costs ₹1499 and includes a padded laptop compartment.",
    "coffee maker": "Coffee Maker costs ₹5499 and supports one-touch brewing.",
    "gaming mouse": "Gaming Mouse costs ₹1299 and includes RGB lighting."
}

# -------------------------
# Session State
# -------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------
# Display History
# -------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -------------------------
# Rule-Based Bot
# -------------------------
def chatbot_response(user_text):

    text = user_text.lower()

    # Product Questions
    for product, details in products.items():
        if product in text:
            return details

    # Delivery
    if "delivery" in text or "shipping" in text:
        return (
            "Standard delivery takes 3-5 business days. "
            "Express delivery takes 1-2 business days."
        )

    # Refunds
    if "refund" in text:
        return (
            "Refunds are processed within 5-7 business days "
            "after approval."
        )

    # Returns
    if "return" in text:
        return (
            "Products can be returned within 30 days "
            "of delivery."
        )

    # Payment Methods
    if "payment" in text or "upi" in text or "card" in text:
        return (
            "We accept UPI, Credit Cards, Debit Cards, "
            "Net Banking and Wallets."
        )

    # Order Status
    if "order" in text or "status" in text:
        return (
            "Please provide your order ID. "
            "For demo purposes all orders are marked as 'In Transit'."
        )

    # Greetings
    if any(word in text for word in ["hi", "hello", "hey"]):
        return (
            "Hello! I'm MiniStore Support. "
            "How can I assist you today?"
        )

    return (
        "I can help with products, delivery, refunds, returns, "
        "payments, and order status."
    )

# -------------------------
# Chat Input
# -------------------------
user_input = st.chat_input(
    "Ask me anything about MiniStore..."
)

if user_input:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    response = chatbot_response(user_input)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    with st.chat_message("assistant"):
        st.markdown(response)