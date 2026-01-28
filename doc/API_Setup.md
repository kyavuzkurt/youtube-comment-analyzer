# API Setup

## Create a Project in Google Cloud Console

- Go to the [Google Cloud Console](https://console.cloud.google.com/) and create a new project (eg. YT-comment-analysis).

- Navigate to the "APIs & Services" > "Library" section.

- Click on "Enable APIs and Services" and search for the following APIs:
  - YouTube Data API v3
  - Gemini API

## Generate Credentials

- In the "APIs & Services" > "Credentials" section, click on "Create Credentials" and select "API Key".

- You may want to restrict the API key to specific APIs for security purposes. Click on "Restrict Key" and select the YouTube Data API v3 and Gemini API.

- Copy the generated API key. Paste it into the `.env.template` file in the project root, replacing `your_google_api_key_here` with your actual API key:

  ```
  GOOGLE_API_KEY=your_google_api_key_here
  ```
- Save the `.env.template` file as `.env`.

## Verify API Key Setup

To verify that your API key is set up correctly, you can run the verification script provided in the project:

```bash
uv run src/verify_api_keys.py
```

If the verification is successful, you are ready to use the YouTube Comment Analyzer.
