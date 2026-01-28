# Youtube Comment Analyzer

This project analyzes YouTube comments using Google's Gemini API to provide insights and summaries of viewer feedback.

## Installation

First, install uv to manage dependencies

<details>
<summary><b>Linux & macOS</b></summary>

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

</details>

<details>
<summary><b>Windows</b></summary>

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

</details>

Then, install the required packages:

```bash
uv sync
```

To set up your API key, please follow the instructions in the [API Setup](docs/API_SETUP.md).

After setting up your API key, change the name of `.env.template` to `.env` and add your Google API key in the **your_google_api_key_here** placeholder.

## How to Use

After you have set up your environment and API keys, you can run the verification script to make sure your API keys are working correctly:

```bash
uv run src/verify_api_keys.py
```
If the verification is successful, you can proceed to scrape YouTube comments and analyze them:

```bash
uv run main.py
```

All the comments will be saved in the `data/<video_id>.csv` file, and the analysis results will be saved in the `data/<video_id>.txt` file.

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Contact
For any questions or suggestions, please open an issue or contact the me at k.yavuzkurt1@gmail.com


