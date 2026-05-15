import streamlit as st
import transformers
from transformers import pipeline

# Page configuration
st.set_page_config(
    page_title="Movie Sentiment Analyzer",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern dark-themed UI
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background-color: #0E1117;
        color: #FAFAFA;
    }
    
    /* Header styling */
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        color: #FF4B4B;
        text-align: center;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .sub-header {
        font-size: 1.2rem;
        color: #A0AEC0;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    /* Text area styling */
    .stTextArea textarea {
        background-color: #1E2530 !important;
        color: #FFFFFF !important;
        border-radius: 10px !important;
        border: 1px solid #FF4B4B !important;
        padding: 15px !important;
        font-size: 1.1rem !important;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .stTextArea textarea:focus {
        border: 2px solid #FF4B4B !important;
        box-shadow: 0 0 10px rgba(255, 75, 75, 0.5) !important;
    }
    
    /* Button styling */
    .stButton>button {
        background: linear-gradient(90deg, #FF4B4B 0%, #FF8F8F 100%);
        color: white !important;
        border: none !important;
        border-radius: 25px !important;
        padding: 10px 25px !important;
        font-size: 1.2rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        width: 100%;
        box-shadow: 0 4px 15px rgba(255, 75, 75, 0.4);
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(255, 75, 75, 0.6);
    }
    
    /* Results container */
    .result-container {
        background-color: #1E2530;
        border-radius: 15px;
        padding: 25px;
        margin-top: 20px;
        border-left: 5px solid #FF4B4B;
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
    }
    
    /* Footer styling */
    .footer {
        text-align: center;
        padding: 20px;
        margin-top: 50px;
        font-size: 0.9rem;
        color: #A0AEC0;
        border-top: 1px solid #2D3748;
    }
</style>
""", unsafe_allow_html=True)

# Application Header
st.markdown('<div class="main-header">🎬 AI Movie Sentiment Analyzer</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Discover the hidden emotions in movie reviews using AI</div>', unsafe_allow_html=True)

# Sidebar Configuration
with st.sidebar:
    st.title("About App")
    st.info("This application uses Natural Language Processing to analyze movie reviews and predict their sentiment as Positive, Negative, or Neutral.")
    
    st.title("Technologies Used")
    st.markdown("""
    - 🐍 **Python**
    - 👑 **Streamlit**
    - 🤗 **Hugging Face Transformers**
    - 🔥 **PyTorch**
    """)
    
    st.title("Developer Info")
    st.markdown("Built with passion for AI and Web Development. Ready for deployment on Streamlit Community Cloud.")

# Load the NLP Model
@st.cache_resource
def load_model():
    """
    Load the sentiment analysis model.
    Using @st.cache_resource ensures the model is only loaded once, optimizing performance.
    """
    # Using the default sentiment-analysis pipeline
    return pipeline("sentiment-analysis")

# Try loading the model, handle exceptions gracefully
try:
    classifier = load_model()
except Exception as e:
    st.error(f"Error loading the sentiment model: {e}")
    st.stop()

# Main Interface
st.markdown("### 📝 Enter Movie Review")
user_input = st.text_area("Type or paste your review here...", height=150, placeholder="E.g., I absolutely loved this movie! The acting was phenomenal and the plot was gripping from start to finish.", label_visibility="collapsed")

# Analyze Button
if st.button("🔍 Analyze Sentiment"):
    if not user_input.strip():
        st.warning("⚠️ Please enter a movie review before analyzing.")
    else:
        with st.spinner("🤖 AI is analyzing your review..."):
            try:
                # Perform prediction
                result = classifier(user_input)[0]
                label = result['label']
                score = result['score']
                
                # Sentiment Mapping logic
                # The default pipeline returns POSITIVE or NEGATIVE.
                # We map low confidence scores to Neutral to fulfill the 3-class requirement.
                sentiment = ""
                emoji = ""
                
                if label == "POSITIVE":
                    if score > 0.6:
                        sentiment = "Positive"
                        emoji = "😄"
                    else:
                        sentiment = "Neutral"
                        emoji = "😐"
                else: # NEGATIVE
                    if score > 0.6:
                        sentiment = "Negative"
                        emoji = "😠"
                    else:
                        sentiment = "Neutral"
                        emoji = "😐"

                # Display Results
                st.markdown(f"""
                <div class="result-container">
                    <h3 style="margin-top: 0;">Analysis Result</h3>
                    <h1 style="font-size: 3rem; margin: 10px 0;">{emoji} {sentiment}</h1>
                    <p style="font-size: 1.2rem; color: #A0AEC0;">Confidence Score: <strong>{score:.2%}</strong></p>
                </div>
                """, unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"An error occurred during analysis: {e}")

# Footer
st.markdown('<div class="footer">Built with ❤️ using Streamlit and Hugging Face AI</div>', unsafe_allow_html=True)
