# 🎬 Movie Sentiment Analyzer

A modern, visually attractive, and beginner-friendly web application that classifies movie reviews as Positive, Negative, or Neutral using Natural Language Processing (NLP) and a pretrained Hugging Face Transformers model.

## 🌟 Features
- **AI-Powered Sentiment Analysis**: Leverages Hugging Face's `transformers` library to accurately detect emotions in text.
- **Modern UI**: Features a sleek, responsive, dark-themed UI built with custom CSS.
- **Confidence Scoring**: Displays the AI's confidence percentage for its prediction.
- **Caching**: Uses `@st.cache_resource` for optimized, lightning-fast model loading.
- **Ready to Deploy**: Fully configured for seamless deployment on Streamlit Community Cloud.

## 💻 Tech Stack
- **Python**: Core programming language.
- **Streamlit**: Web application framework.
- **Hugging Face Transformers**: For the `sentiment-analysis` NLP pipeline.
- **PyTorch**: Deep learning backend for Transformers.

## 🚀 Installation & Local Execution

Follow these steps to run the application on your local machine:

1. **Clone the repository** (if using git) or download the files.
2. **Navigate to the project directory**:
   ```bash
   cd movie-sentiment-analyzer
   ```
3. **Install the required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the Streamlit application**:
   ```bash
   streamlit run app.py
   ```
5. **Open your browser**:
   The app will automatically open in your default browser at `http://localhost:8501`.

## ☁️ Deployment Instructions

This app is ready to be deployed on **Streamlit Community Cloud**.

1. Create a GitHub repository and commit your files (`app.py`, `requirements.txt`, `README.md`).
   ```bash
   git init
   git add .
   git commit -m "Initial commit for Movie Sentiment Analyzer"
   git branch -M main
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```
2. Go to [Streamlit Community Cloud](https://streamlit.io/cloud).
3. Click on **New App**.
4. Connect your GitHub account and select your repository.
5. Set the **Main file path** to `app.py`.
6. Click **Deploy!**
