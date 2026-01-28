from google import genai
from google.genai import types
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

def analyze_youtube_comments(csv_file, custom_prompt=None):
    """
    Analyze YouTube comments from a CSV file using Gemini.
    
    Args:
        csv_file: Path to CSV file with comments
        custom_prompt: Optional custom analysis prompt
    
    Returns:
        Analysis text from Gemini
    """
    # Load comments from CSV
    df = pd.read_csv(csv_file)
    
    if df.empty:
        return "No comments found in the CSV file."
    
    comments_text = "\n".join([f"- {comment}" for comment in df['comment'].tolist()])
    
    # Default prompt if none provided
    if custom_prompt is None:
        custom_prompt = """
Analyze the following YouTube comments. 
Provide:
1. Overall sentiment (positive, negative, neutral)
2. Top 3 most common themes or topics
3. Any notable technical questions or concerns

Format your response in clear markdown.
"""
    
    # Initialize Gemini
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("API key not found. Set GOOGLE_API_KEY or GEMINI_API_KEY in .env file")
    
    client = genai.Client(api_key=api_key)
    
    # Combine prompt with comments
    full_prompt = f"""{custom_prompt}

Comments:
{comments_text}
"""
    
    # Generate analysis using the new API
    response = client.models.generate_content(
        model='gemini-2.5-flash-lite',
        contents=full_prompt
    )
    
    return response.text