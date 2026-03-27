# frontend/dashboard.py

import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import json

# ✅ Page Configuration
st.set_page_config(
    page_title="Sentiment Analysis Dashboard",
    page_icon="😊",
    layout="wide"
)

# ✅ Header
st.title("😊 Sentiment Analysis Dashboard")
st.markdown("""
Analyze the sentiment and emotions behind any text instantly.
Upload a **CSV file**, **PDF file**, or type **plain text** below.
""")

st.divider()

# ✅ Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    st.markdown("**API URL**")
    api_url = st.text_input(
        "API URL",
        value="http://127.0.0.1:5000",
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("### 📊 About")
    st.markdown("""
    This dashboard uses:
    - **VADER** for sentiment scoring
    - **TextBlob** for emotion detection
    - **Flask** backend API
    """)

# ✅ Three tabs for different input types
tab1, tab2, tab3 = st.tabs([
    "📝 Plain Text",
    "📁 CSV File",
    "📄 PDF File"
])

# =====================================
# TAB 1 - Plain Text Analysis
# =====================================
with tab1:
    st.subheader("📝 Analyze Plain Text")
    
    text_input = st.text_area(
        "Enter your text here",
        placeholder="Type or paste any text here...",
        height=150
    )
    
    if st.button("🔍 Analyze Text", type="primary"):
        if text_input.strip():
            with st.spinner("Analyzing..."):
                try:
                    response = requests.post(
                        f"{api_url}/analyze/text",
                        json={"text": text_input}
                    )
                    result = response.json()
                    
                    # Show results
                    st.divider()
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Sentiment", result['sentiment'])
                    with col2:
                        st.metric("Emotion", result['emotion'])
                    with col3:
                        st.metric("Compound Score", result['compound'])
                    
                    # Scores bar chart
                    scores_df = pd.DataFrame({
                        'Type': ['Positive', 'Negative', 
                                 'Neutral', 'Subjectivity'],
                        'Score': [
                            result.get('polarity', 0),
                            abs(result.get('compound', 0)) 
                            if result['sentiment'] == 'Negative' else 0,
                            1 - abs(result.get('polarity', 0)),
                            result.get('subjectivity', 0)
                        ]
                    })
                    
                    fig = px.bar(
                        scores_df,
                        x='Type',
                        y='Score',
                        color='Type',
                        title="Sentiment Scores Breakdown"
                    )
                    st.plotly_chart(fig, use_container_width=True)
                    
                except Exception as e:
                    st.error(f"Error connecting to API: {e}")
        else:
            st.warning("Please enter some text first!")

# =====================================
# TAB 2 - CSV File Analysis
# =====================================
with tab2:
    st.subheader("📁 Analyze CSV File")
    st.markdown("Upload a CSV file with a column named **review**, **text**, or **comment**")
    
    csv_file = st.file_uploader(
        "Choose a CSV file",
        type=['csv']
    )
    
    if csv_file and st.button("🔍 Analyze CSV", type="primary"):
        with st.spinner("Analyzing all reviews..."):
            try:
                response = requests.post(
                    f"{api_url}/analyze/csv",
                    files={"file": csv_file}
                )
                data = response.json()
                results = data['results']
                
                st.success(f"✅ Analyzed {data['total']} reviews!")
                st.divider()
                
                # Summary metrics
                df = pd.DataFrame(results)
                col1, col2, col3 = st.columns(3)
                
                positive = len(df[df['sentiment'] == 'Positive'])
                negative = len(df[df['sentiment'] == 'Negative'])
                neutral = len(df[df['sentiment'] == 'Neutral'])
                
                with col1:
                    st.metric("✅ Positive", positive)
                with col2:
                    st.metric("❌ Negative", negative)
                with col3:
                    st.metric("😐 Neutral", neutral)
                
                # Pie chart
                pie_df = pd.DataFrame({
                    'Sentiment': ['Positive', 'Negative', 'Neutral'],
                    'Count': [positive, negative, neutral]
                })
                
                fig = px.pie(
                    pie_df,
                    values='Count',
                    names='Sentiment',
                    title="Sentiment Distribution",
                    color='Sentiment',
                    color_discrete_map={
                        'Positive': '#00CC96',
                        'Negative': '#EF553B',
                        'Neutral': '#636EFA'
                    }
                )
                st.plotly_chart(fig, use_container_width=True)
                
                # Results table
                st.subheader("📋 Detailed Results")
                st.dataframe(df, use_container_width=True)
                
            except Exception as e:
                st.error(f"Error connecting to API: {e}")

# =====================================
# TAB 3 - PDF File Analysis
# =====================================
with tab3:
    st.subheader("📄 Analyze PDF File")
    st.markdown("Upload a PDF file to analyze sentiment of each paragraph")
    
    pdf_file = st.file_uploader(
        "Choose a PDF file",
        type=['pdf']
    )
    
    if pdf_file and st.button("🔍 Analyze PDF", type="primary"):
        with st.spinner("Analyzing PDF..."):
            try:
                response = requests.post(
                    f"{api_url}/analyze/pdf",
                    files={"file": pdf_file}
                )
                data = response.json()
                results = data['results']
                
                st.success(f"✅ Analyzed {data['total']} paragraphs!")
                st.divider()
                
                # Results table
                df = pd.DataFrame(results)
                
                # Summary metrics
                col1, col2, col3 = st.columns(3)
                positive = len(df[df['sentiment'] == 'Positive'])
                negative = len(df[df['sentiment'] == 'Negative'])
                neutral = len(df[df['sentiment'] == 'Neutral'])
                
                with col1:
                    st.metric("✅ Positive", positive)
                with col2:
                    st.metric("❌ Negative", negative)
                with col3:
                    st.metric("😐 Neutral", neutral)
                
                st.subheader("📋 Detailed Results")
                st.dataframe(df, use_container_width=True)
                
            except Exception as e:
                st.error(f"Error connecting to API: {e}")