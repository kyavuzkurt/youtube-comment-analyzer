#!/usr/bin/env python3
from src.scraper import scrape_and_export, extract_video_id
from src.analyzer import analyze_youtube_comments
import os

def main():
    print("=" * 60)
    print("YouTube Comment Analyzer")
    print("=" * 60)
    
    # Get YouTube link
    youtube_url = input("\nEnter YouTube video URL: ").strip()
    
    if not youtube_url:
        print("Error: No URL provided")
        return
    
    # Get custom prompt (optional)
    print("\nEnter your analysis prompt (or press Enter for default):")
    custom_prompt = input().strip()
    
    if not custom_prompt:
        custom_prompt = None  # Will use default prompt
    
    print("\n" + "=" * 60)
    print("Step 1: Scraping comments...")
    print("=" * 60)
    
    try:
        # Scrape comments
        df = scrape_and_export(youtube_url)
        
        # Get the CSV file path
        video_id = extract_video_id(youtube_url)
        csv_path = os.path.join("data", f"{video_id}_comments.csv")
        
        print("\n" + "=" * 60)
        print("Step 2: Analyzing comments with Gemini...")
        print("=" * 60)
        
        # Analyze comments
        analysis = analyze_youtube_comments(csv_path, custom_prompt)
        
        print("\n" + "=" * 60)
        print("Analysis Results:")
        print("=" * 60)
        print(f"\n{analysis}\n")
        
        # Save analysis to file
        analysis_path = os.path.join("data", f"{video_id}_analysis.txt")
        with open(analysis_path, "w") as f:
            f.write(analysis)
        
        print("=" * 60)
        print(f"Analysis saved to: {analysis_path}")
        print(f"Comments saved to: {csv_path}")
        print("=" * 60)
        
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
