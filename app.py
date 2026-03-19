import streamlit as st
from solver import solve_equation, derivative, integral, solve_arithmetic
from graph import plot_graph
from ai_explainer import explain_math
from utils import detect_type

# Page config
st.set_page_config(page_title="MathGenie AI", layout="wide")

# Styling
st.markdown("""
<style>
body {
    background-color: #0e1117;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("🧞 MathGenie AI")

# Sidebar
st.sidebar.title("⚙️ Settings")
mode = st.sidebar.selectbox("Difficulty", ["Easy", "Medium", "Advanced"])

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Tabs
tab1, tab2 = st.tabs(["🔍 Solve", "📈 Graph"])

# Chat UI
with tab1:
    user_input = st.chat_input("Ask a math question...")

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})

        task = detect_type(user_input)

        response = ""

        if task == "equation":
            expr = user_input.replace("=", "-(") + ")"
            sol, factored = solve_equation(expr)
            response += f"✅ Solutions: {sol}\n"
            response += f"🔢 Factored form: {factored}\n"
            explanation = explain_math(user_input)
            response += f"\n💡 Explanation:\n{explanation}"

        elif task == "derivative":
            expr = user_input.replace("derivative of", "").replace("differentiate", "").strip()
            response = f"📐 Derivative: {derivative(expr)}"

        elif task == "integral":
            expr = user_input.replace("integral of", "").replace("integrate", "").strip()
            response = f"∫ Integral: {integral(expr)}"

        elif task == "arithmetic":
            result = solve_arithmetic(user_input)
            response = f"✅ Answer: {result}"
            explanation = explain_math(user_input)
            response += f"\n\n💡 Explanation:\n{explanation}"

        else:
            response = "❓ Could not understand the problem. Try phrasing like: 'derivative of x**2', 'solve x**2 - 4 = 0', or just '2 + 2'."

        st.session_state.messages.append({"role": "assistant", "content": response})

    # Display chat
    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).write(msg["content"])


# Graph Tab
with tab2:
    expr = st.text_input("Enter function to plot (e.g. x**2 - 4*x + 3)")

    if expr:
        fig, roots, vertex = plot_graph(expr)

        if fig:
            st.plotly_chart(fig)
            st.write("🔍 Roots:", roots)
            if vertex:
                st.write(" Vertex:", vertex)
        else:
            st.write(" Invalid expression")