import pandas as pd
from googleapiclient.discovery import build
from dotenv import load_dotenv
import os
import re
from urllib.parse import urlparse, parse_qs

load_dotenv()

def extract_video_id(youtube_url):
    """Extract video ID from various YouTube URL formats."""
    # Handle youtu.be short links
    if "youtu.be/" in youtube_url:
        return youtube_url.split("youtu.be/")[-1].split("?")[0]
    
    # Handle youtube.com links
    parsed = urlparse(youtube_url)
    if "youtube.com" in parsed.netloc:
        return parse_qs(parsed.query).get('v', [None])[0]
    
    # If it's just a video ID
    if len(youtube_url) == 11 and youtube_url.isalnum():
        return youtube_url
    
    raise ValueError(f"Invalid YouTube URL: {youtube_url}")

def get_youtube_comments(video_id, api_key):
    youtube = build("youtube", "v3", developerKey=api_key)
    comments = []
    
    # Initial request
    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=100,
        textFormat="plainText"
    )
    
    while request:
        response = request.execute()
        for item in response['items']:
            snippet = item['snippet']['topLevelComment']['snippet']
            comments.append({
                "author": snippet['authorDisplayName'],
                "comment": snippet['textDisplay'],
                "likes": snippet['likeCount'],
                "published_at": snippet['publishedAt']
            })
        
        # Pagination: check for more comments
        if 'nextPageToken' in response:
            request = youtube.commentThreads().list(
                part="snippet",
                videoId=video_id,
                pageToken=response['nextPageToken'],
                maxResults=100,
                textFormat="plainText"
            )
        else:
            break
            
    return pd.DataFrame(comments)

def scrape_and_export(youtube_url, api_key=None):
    """Scrape comments from YouTube URL and export to CSV in data/ directory."""
    if api_key is None:
        api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        raise ValueError("API key not found. Set YOUTUBE_API_KEY or GOOGLE_API_KEY in .env file")
    
    # Extract video ID from URL
    video_id = extract_video_id(youtube_url)
    
    # Create data directory if it doesn't exist
    data_dir = os.path.join(os.path.dirname(__file__), "..", "data")
    os.makedirs(data_dir, exist_ok=True)
    
    # Get comments
    df = get_youtube_comments(video_id, api_key)
    
    # Create filename from video ID
    csv_path = os.path.join(data_dir, f"{video_id}_comments.csv")
    df.to_csv(csv_path, index=False)
    
    print(f"Exported {len(df)} comments to {csv_path}")
    return df
