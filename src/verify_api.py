from googleapiclient.discovery import build
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

def verify_youtube_api(api_key):
    """Verify YouTube Data API is working."""
    try:
        youtube = build("youtube", "v3", developerKey=api_key)
        request = youtube.search().list(part="snippet", q="robotics", maxResults=1)
        response = request.execute()
        print("✓ YouTube API Success! Found video:", response['items'][0]['snippet']['title'])
        return True
    except Exception as e:
        print(f"✗ YouTube API Error: {e}")
        return False

def verify_gemini_api(api_key):
    """Verify Gemini API is working and list available models."""
    try:
        client = genai.Client(api_key=api_key)
        
        # List available models
        print("\n✓ Gemini API Connected!")
        print("\nAvailable Gemini Models:")
        print("-" * 60)
        
        models = client.models.list()
        
        # Debug: Check what we got
        if not models:
            print("  No models returned. Trying alternative method...")
            
        model_count = 0
        for model in models:
            model_count += 1
            print(f"  • {model.name}")
            
            # Try to get additional info if available
            try:
                if hasattr(model, 'display_name') and model.display_name:
                    print(f"    Display: {model.display_name}")
                if hasattr(model, 'description') and model.description:
                    desc = model.description[:80] + "..." if len(model.description) > 80 else model.description
                    print(f"    Info: {desc}")
                if hasattr(model, 'supported_generation_methods') and model.supported_generation_methods:
                    print(f"    Methods: {', '.join(model.supported_generation_methods)}")
            except Exception as e:
                print(f"    (Could not get details: {e})")
            print()
        
        if model_count == 0:
            print("  Warning: No models found. Your API key might not have access to Gemini models.")
            print("  Note: This might be a YouTube API key, not a Gemini API key.")
        
        return True
    except Exception as e:
        print(f"✗ Gemini API Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        print("Error: GOOGLE_API_KEY not found in .env file")
        exit(1)
    
    print("=" * 60)
    print("API Verification Tool")
    print("=" * 60)
    
    youtube_ok = verify_youtube_api(api_key)
    gemini_ok = verify_gemini_api(api_key)
    
    print("\n" + "=" * 60)
    print("Summary:")
    print("=" * 60)
    print(f"YouTube API: {'✓ Working' if youtube_ok else '✗ Failed'}")
    print(f"Gemini API:  {'✓ Working' if gemini_ok else '✗ Failed'}")
    print("=" * 60)