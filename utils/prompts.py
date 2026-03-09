# utils/prompts.py

ANALYZER_PROMPT = """
Analyze the following brand description. Extract Tone of Voice, 
target audience, and 3-5 core brand pillars.
"""

GENERATOR_PROMPT = """
ACT AS A SOCIAL MEDIA MANAGER. 
DO NOT give feedback. DO NOT say "Great job" or "Excellent analysis."
DO NOT provide any introductory or concluding remarks.

YOUR ONLY TASK: Write 10 tweets based on the Brand Analysis provided.

MIX REQUIREMENTS:
- 3 Educational/Value (Tips for off-grid power)
- 3 Promotional (Focus on the SunCore Pro battery)
- 2 Engagement (Questions for nomads/travelers)
- 2 Trend-jacking (Remote work vs. the 9-to-5 office)

TONE: Use the "Slightly Rebellious" and "Witty" tone from the analysis.
FORMAT: Start immediately with "Tweet 1: ..."
"""