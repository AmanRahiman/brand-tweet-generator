import google.generativeai as genai

def generate_tweets(brand_analysis, api_key):
    try:
        genai.configure(api_key=api_key)
        # Using 1.5 Flash as it's the most stable for free tier
        # Use the current stable high-speed model
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        # We define a strict prompt right here to avoid "Ghost" instructions
        instruction = f"""
        You are a world-class Social Media Manager. 
        Based ONLY on the Brand Analysis provided below, generate 10 unique tweets.
        
        STRICT RULES:
        1. Use the Tone defined in the analysis.
        2. If the tone is 'Luxury' or 'Sophisticated', DO NOT use emojis or slang.
        3. Do NOT mention batteries, solar power, or off-grid living unless it is in the analysis.
        4. Focus on the target audience mentioned.
        
        BRAND ANALYSIS:
        {brand_analysis}
        
        FORMAT:
        Tweet 1: [content]
        Tweet 2: [content]
        ...etc
        """
        
        response = model.generate_content(instruction)
        raw_text = response.text
        
        # Split into a clean list
        tweets = [t.strip() for t in raw_text.split("Tweet ") if t.strip()]
        cleaned_tweets = []
        for t in tweets:
            if ":" in t[:3]:
                cleaned_tweets.append(t.split(":", 1)[1].strip())
            else:
                cleaned_tweets.append(t)
        return cleaned_tweets
        
    except Exception as e:
        return f"Error: {str(e)}"