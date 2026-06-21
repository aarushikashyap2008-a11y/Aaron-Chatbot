import google.genai as genai

API_KEY = "YOUR_API_KEY"

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-1.5-flash")

def get_gemini_response(message):
    try:
        response = model.generate_content(message)
        return response.text
    except Exception as e:
        return f"API Error: {e}"
