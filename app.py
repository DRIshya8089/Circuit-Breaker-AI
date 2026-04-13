import streamlit as st
import google.generativeai as genai
from PIL import Image

# --- Page Configuration ---
st.set_page_config(
    page_title="AI Circuit Analyzer",
    page_icon="⚡",
    layout="centered"
)

# --- Custom Styling ---
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stSecondaryAction {
        color: #00d4ff !important;
    }
    h1 {
        color: #00d4ff;
        font-family: 'Helvetica Neue', sans-serif;
    }
    .stAlert {
        background-color: #1a1c24;
        border: 1px solid #00d4ff;
        color: #ffffff;
    }
    .block-container {
        padding-top: 2rem;
    }
    </style>
    """, unsafe_allow_html=True)

# --- App Header ---
st.title("⚡ AI Circuit Vision")
st.subheader("Transform schematics into detailed reports")
st.info("Upload a circuit diagram, and Gemini AI will analyze components, connections, and potential errors.")

# --- Sidebar Configuration ---
with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("Enter Google API Key:", type="password")
    st.markdown("---")
    st.markdown("### How to use:")
    st.write("1. Provide your API Key.")
    st.write("2. Upload a clear image of a circuit.")
    st.write("3. Wait for the AI to deconstruct the logic.")

# --- Logic & AI Processing ---
if api_key:
    try:
        genai.configure(api_key=api_key)
        # UPDATED: Using the current 2026 stable model to avoid 404 errors
        model = genai.GenerativeModel('gemini-3-flash')
    except Exception as e:
        st.error(f"Configuration Error: {e}")

    uploaded_file = st.file_uploader("Choose a circuit diagram image...", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        
        # Display the uploaded image nicely
        col1, col2, col3 = st.columns([1, 4, 1])
        with col2:
            st.image(image, caption="Uploaded Circuit Diagram", use_container_width=True)

        if st.button("Analyze Circuit"):
            try:
                with st.status("🔍 Analyzing connections and components...", expanded=True) as status:
                    st.write("Interpreting schematic...")
                    
                    analysis_prompt = """
                    Analyze the provided circuit diagram image. Provide a brief introduction on what this circuit does, then explain it using the following four blocks:
                    
                    1. **Component Block**: List exact components and the specific version/value used.
                    2. **Alternatives Block**: Explain why these components were chosen and list viable alternatives (e.g., if a 1k resistor is used, suggest other values that might work in this specific context).
                    3. **Pin Differentiation Block**: Detail which pins are used, where they connect, and why. Explain any shorted connections. Use wire colors from the diagram for clarity.
                    4. **Diagnostics & Suggestions**: Identify any errors and provide critical practical suggestions (like power source limits) to avoid mistakes during physical assembly.

                    Keep the explanation crisp, professional, and beginner-friendly. Format with clear Markdown headings and bullet points.
                    """

                    # Generate Response
                    response = model.generate_content([analysis_prompt, image])
                    status.update(label="Analysis Complete!", state="complete", expanded=False)

                # --- Display Response in Readable UI ---
                st.markdown("---")
                st.markdown("### 📋 Circuit Analysis Report")
                
                with st.container():
                    st.markdown(response.text)
                    
            except Exception as e:
                st.error(f"Analysis Failed: {e}")
                st.info("Ensure your API Key is valid and has access to Gemini 3 models.")
else:
    st.warning("Please enter your Google API Key in the sidebar to begin.")

# --- Footer ---
st.markdown("---")
st.caption("AI Circuit Analyzer | Powered by Gemini 3 Flash (2026)")
