import google.generativeai as genai
import os

# 1. Secure API Key Configuration
# It first checks if you saved it to your computer's environment variables.
# If not, it falls back to the string you paste below.
api_key = os.environ.get("AIzaSyDwqyxM6Gzw8UpH7Upjwi4TVOuDlRXdfFA")

if not api_key or api_key == "":
    # PASTE YOUR NEW, SECURE API KEY HERE
    api_key = "AIzaSyDwqyxM6Gzw8UpH7Upjwi4TVOuDlRXdfFA" 

genai.configure(api_key=api_key)

# 2. Initialize the Gemini Model with System Instructions Natively
# This tells Gemini exactly how to behave (the JARVIS persona) for every request.
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction="You are JARVIS, a smart voice assistant like Alexa. Keep answers short and clear."
)

# 3. The Processing Function called by main.py
def aiProcess(command):
    try:
        # We pass the raw text command directly to the model.
        # The native system_instruction handles wrapping it in the JARVIS identity.
        response = model.generate_content(command)
        
        # Returns the cleaned text response back to main.py
        return response.text.strip()
        
    except Exception as e:
        print("AI Error in client.py:", e)
        return "Sorry boss, I encountered an error processing that request."