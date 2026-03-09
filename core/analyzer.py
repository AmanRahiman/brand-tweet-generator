import google.generativeai as genai
from utils.prompts import ANALYZER_PROMPT

def analyze_brand(brand_input, api_key):
    try:
        genai.configure(api_key=api_key)
        # Using the fully qualified stable name
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        full_prompt = f"{ANALYZER_PROMPT}\n\nBrand Info: {brand_input}"
        response = model.generate_content(full_prompt)
        
        return response.text
    except Exception as e:
        return f"API Error: {str(e)}"