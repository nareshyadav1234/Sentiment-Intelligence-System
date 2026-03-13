# 🧠 AI Sentiment Intelligence System
**A Full-Stack Machine Learning Application for Real-Time Sentiment Analysis**

---

## 🚀 Project Overview
This project is an advanced **Sentiment Analysis Engine** that classifies text data into "Positive" or "Negative" sentiments. Using a massive dataset of **50,000 IMDB movie reviews**, the AI has been trained to understand the nuances of human emotions in written feedback.


## ✨ Features
- **Real-Time Analysis:** Get instant results as you type.
- **Modern UI:** Premium Glassmorphism design with smooth animations.
- **Scalable Backend:** Powered by Flask and Python.
- **High Accuracy:** Trained on 50,000 data points using Natural Language Processing (NLP).

---

## 🛠️ Tech Stack
| Category | Technology |
| :--- | :--- |
| **Language** | Python 3.10+ |
| **ML Libraries** | Scikit-Learn, Pandas, Pickle |
| **Web Framework** | Flask |
| **Frontend** | HTML5, CSS3 (Modern UI), JavaScript |
| **Dataset** | IMDB Movie Reviews (Kaggle) |

---

## 🏗️ Technical Architecture
1. **Data Pre-processing:** Cleaned 50,000 reviews by removing HTML tags and noise.
2. **Feature Extraction:** Used `TfidfVectorizer` to convert text into mathematical vectors.
3. **Model:** Implemented `Multinomial Naive Bayes` for fast and accurate classification.
4. **Deployment:** Integrated the trained model (`.pkl`) with a Flask web server.


---

## 📂 Project Structure
```text
├── model/
│   ├── sentiment_model.pkl   # The trained AI brain
│   └── vectorizer.pkl        # Text-to-number transformer
├── static/
│   ├── static.css            # Premium styling
│   └── static.js             # Interactivity
├── template/
│   └── template.html         # Modern UI layout
├── app.py                    # Flask server controller
└── IMDB Dataset.csv          # Training data source
