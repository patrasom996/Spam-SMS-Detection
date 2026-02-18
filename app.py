import streamlit as st
import joblib

st.set_page_config(page_title="Spam SMS Detector",layout="centered")


st.markdown("""
    <style>
   
    .stTextArea textarea {font-size: 16px;}
    .stButton>button {width: 100%; background-color: #007bff; color: white; font-weight: bold;}
    
    
    .spam {
        background-color: #d32f2f; /* Deep Red */
        padding: 20px; 
        border-radius: 10px; 
        border-left: 5px solid #b71c1c;
        color: #ffffff !important; /* Force white text */
        box-shadow: 2px 2px 5px rgba(0,0,0,0.3);
    }
    
    
    .ham {
        background-color: #388e3c; /* Deep Green */
        padding: 20px; 
        border-radius: 10px; 
        border-left: 5px solid #1b5e20;
        color: #ffffff !important; /* Force white text */
        box-shadow: 2px 2px 5px rgba(0,0,0,0.3);
    }

    
    .spam h3, .spam p, .ham h3, .ham p {
        color: #ffffff !important;
    }
    
    h3 {margin-top: 0;}
    </style>
""", unsafe_allow_html=True)

st.title("Spam SMS Detector")
st.subheader("Check if a message is Spam or Safe")

try:
    
    model = joblib.load('spam_model.pkl')
    vectorizer = joblib.load('tfidf_vectorizer.pkl')
except FileNotFoundError:
    st.error("Error.")
    st.stop()


user_input = st.text_area("SMS text here:", height=150, placeholder="e.g., URGENT! You have won a 1 week FREE membership...")


if st.button("Check Message"):
    if user_input.strip():
        
        processed_input = vectorizer.transform([user_input])
        
        
        prediction = model.predict(processed_input)[0]
        
        
        st.markdown("---")
        
        if str(prediction).lower() == 'spam':
            st.markdown(f"""
                <div class="spam">
                    <h3>Possible Spam detected!</h3>
                    <p><b>Risk Level: High</b></p>
                    <p>This message contains spam material.</p>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
                <div class="ham">
                    <h3>Normal Message.</h3>
                    <p><b>Status: Legitimate.</b></p>
                    <p>This looks like a normal conversation.</p>
                </div>
            """, unsafe_allow_html=True)
            
    else:
        st.warning("Please enter a message to scan.")