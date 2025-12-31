import streamlit as st
import joblib

# Load the saved model and vectorizer
try:
    model = joblib.load('spam_classifier_model.pkl')
    vectorizer = joblib.load('tfidf_vectorizer.pkl')
except FileNotFoundError:
    st.error("Model or vectorizer files not found. Make sure they are in the same folder as this script.")
    st.stop()

# --- Web App Interface ---

# 1. Title for the app
st.title("📧 Spam Detection App")
st.write("Developed by Himnish Kumar R")
st.write("Enter a message below to check if it's spam or ham (legit).")

# 2. Text input box for user to enter a message
user_input = st.text_area("Your message:")

# 3. Prediction button
if st.button("Check Message"):
    if user_input:
        # Preprocess the input text using the loaded vectorizer
        processed_input = vectorizer.transform([user_input])

        # Make a prediction
        prediction = model.predict(processed_input)[0]
        probability = model.predict_proba(processed_input)

        # Display the result
        if prediction == 'spam':
            st.warning(f"🚨 This looks like SPAM.")
        else:
            st.success(f"✅ This looks like a legitimate message (HAM).")
            
        # Optional: Display the prediction probability
        st.write("---")
        st.write(f"Confidence Score:")
        st.write(f"Spam: {probability[0][1]*100:.2f}%")
        st.write(f"Ham: {probability[0][0]*100:.2f}%")

    else:
        st.warning("Please enter a message to check.")
