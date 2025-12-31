📧 Spam Detection System using Machine Learning

This project implements a Spam Detection System using classical Machine Learning and NLP techniques.
It classifies text messages as Spam or Ham using TF-IDF features and multiple classifiers.

🔍 Project Overview

-Goal: Detect spam messages using ML models
-Dataset: Kaggle SMS Spam Dataset
-Tech Stack: Python, Scikit-learn, NLTK, LightGBM, Streamlit

🧠 Models Used

Model			        Accuracy
Logistic Regression 	~94%
Naive Bayes		        ~95%
LightGBM (Tuned)	    ~96%

📁 Project Structure
spam-detector/
│
├── app.py                     # Streamlit Web App
├── train_model.ipynb          # Model training & evaluation
├── spam_classifier_model.pkl  # Saved ML model
├── tfidf_vectorizer.pkl       # Text vectorizer
├── requirements.txt
├── README.md
└── data/

🚀 How to Run Locally
git clone https://github.com/your-username/spam-detector.git
cd spam-detector
pip install -r requirements.txt
streamlit run app.py

🧪 Example Prediction

Input:

“Congratulations! You’ve won a free iPhone.”

Output:
🚨 Spam (Confidence: 98%)

📸 Application Demo

Spam Detection Example
![Spam Example](Screenshots/Demo_1.png)

Legitimate Message Detection
![Ham Example](Screenshots/Demo_2.png)

Confidence Prediction Output
![Confidence Output](Screenshots/Demo_3.png)


🔮 Future Improvements

-Add deep learning (LSTM / BERT)
-Deploy on Hugging Face or Streamlit Cloud
-Add API support using FastAPI
-Explain predictions using SHAP

👨‍💻 Author

Himnish Kumar R
Data Science | Machine Learning | NLP
📧 Email: himnishkumar0@gmail.com