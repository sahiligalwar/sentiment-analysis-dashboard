# 😊 Sentiment Analysis Dashboard

A full-stack AI dashboard that analyzes sentiment 
and emotions from text, CSV files, and PDF files.

## 🎯 What it does
- Analyzes text as **Positive, Negative or Neutral**
- Detects basic emotions — **Happy, Sad, Angry, Calm**
- Accepts **plain text, CSV files and PDF files**
- Displays results in a beautiful **interactive dashboard**

## 🛠️ Tech Stack
| Layer | Technology |
|---|---|
| ML / NLP | VADER + TextBlob |
| Backend | Flask (Python) |
| Frontend | Streamlit |
| CSV Reading | Pandas |
| PDF Reading | PyMuPDF |

## 🚀 How to run locally

### 1. Clone the repository
git clone https://github.com/sahiligalwar/sentiment-dashboard.git
cd sentiment-dashboard

### 2. Create virtual environment
py -3.11 -m venv venv
venv\Scripts\activate

### 3. Install dependencies
pip install -r requirements.txt

### 4. Run Flask API
python backend/app.py

### 5. Run Streamlit Dashboard
streamlit run frontend/dashboard.py

### 6. Open browser
http://localhost:8501

## 📊 Screensschot
![alt text](image-2.png)
![alt text](image-3.png)
![alt text](image-4.png)

## 🔮 Future Improvements
- Fine tuned BERT model for higher accuracy
- Sarcasm detection
- Real time Twitter feed analysis
- Mobile responsive design


Sahil Igalwar — https://www.linkedin.com/in/sahil-igalwar-122016244/ — https://github.com/sahiligalwar