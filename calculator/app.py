import streamlit as st

# 1. Page Configuration & Custom CSS for a better UI
st.set_page_config(page_title="Nidhi's Modern Calculator", page_icon="🧮", layout="centered")

st.markdown("""
    <style>
    /* Styling the display screen */
    .calc-display {
        background-color: #1e1e1e;
        color: #00ff66;
        padding: 20px;
        border-radius: 10px;
        font-size: 2.5rem;
        text-align: right;
        font-family: 'Courier New', Courier, monospace;
        margin-bottom: 20px;
        border: 2px solid #333;
        box-shadow: inset 0 0 10px rgba(0,0,0,0.5);
    }
    
    /* Making buttons look uniform and tactile */
    .stButton>button {
        width: 100%;
        height: 60px;
        font-size: 1.5rem !important;
        font-weight: bold;
        border-radius: 8px;
        border: none;
        transition: all 0.2s ease;
    }

    /* FIX FOR MOBILE: Force columns to stay in a horizontal row instead of stacking */
    div[data-testid="stHorizontalBlock"] {
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        gap: 10px !important;
    }
    
    div[data-testid="column"] {
        min-width: 0px !important;
        flex: 1 1 0% !important;
    }
    </style>
""", unsafe_allow_html=True)

# Personalized Header Zone
st.title("🧮 Modern Web Calculator")
st.subheader("Developed by Nidhi")
st.caption("A clean, responsive calculator built using Streamlit.")

# 2. Initialize Session State to store the calculation string
if "expression" not in st.session_state:
    st.session_state.expression = ""

# 3. Helper function to handle button clicks
def press(char):
    if char == "C":
        st.session_state.expression = ""
    elif char == "⌫":
        st.session_state.expression = st.session_state.expression[:-1]
    elif char == "=":
        try:
            expr = st.session_state.expression.replace('×', '*').replace('÷', '/')
            if expr:
                result = eval(expr, {"_builtins_": None}, {})
                if isinstance(result, float) and result.is_integer():
                    result = int(result)
                st.session_state.expression = str(result)
        except ZeroDivisionError:
            st.session_state.expression = "Error: Div by 0"
        except Exception:
            st.session_state.expression = "Error"
    else:
        if "Error" in st.session_state.expression:
            st.session_state.expression = ""
        st.session_state.expression += str(char)

# 4. Calculator Display
display_text = st.session_state.expression if st.session_state.expression else "0"
st.markdown(f'<div class="calc-display">{display_text}</div>', unsafe_allow_html=True)

# 5. Calculator Grid Layout
rows = [
    ["C", "⌫", "(", ")"],
    ["7", "8", "9", "÷"],
    ["4", "5", "6", "×"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

for row in rows:
    cols = st.columns(4)
    for i, button_label in enumerate(row):
        with cols[i]:
            if st.button(button_label, key=f"btn_{button_label}_{i}"):
                press(button_label)
                st.rerun()

# Clean structural divider and footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray;'>© 2026 Nidhi | Built with Python & Streamlit</p>", 
    unsafe_allow_html=True
)