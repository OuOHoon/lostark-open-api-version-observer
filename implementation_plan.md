# Implementation Plan - Lost Ark API Version Observer

This project aims to monitor the Lost Ark Open API Changelog page for version updates and send email notifications when a new version is detected.

## User Requirements
- **Target URL**: `https://developer-lostark.game.onstove.com/changelog`
- **Language**: Python 3.11+
- **Database**: Simple text file (`version.txt`)
- **Notification**: Email via Google SMTP (HTML format)
- **Deployment**: Ubuntu (Crontab)

## Architecture
1.  **`main.py`**: The core script.
    -   **Configuration**: Loads SMTP credentials and target URL from environment variables (`.env`).
    -   **Scraping**: Uses `requests` and `BeautifulSoup` to fetch and parse the changelog page.
    -   **Version Check**: Reads the last known version from `version.txt`.
    -   **Notification**: Sends an email if a new version is found.
    -   **State Update**: Updates `version.txt` with the new version.
2.  **`requirements.txt`**: Dependencies (`requests`, `beautifulsoup4`, `python-dotenv`).
3.  **`README.md`**: Deployment instructions.

## Step-by-Step Implementation
1.  **Setup**: Create `requirements.txt` and `.env.example`.
2.  **Scraper Logic**: Implement the HTML parsing to extract the latest version string (e.g., "V9.0.0").
3.  **Email Logic**: Implement the SMTP sending function with HTML support.
4.  **Main Loop**: Combine scraping, checking, and sending.
5.  **Documentation**: Write the `README.md` with crontab examples.

## Verification
-   Run the script locally to ensure it can fetch the version.
-   Test the email sending (requires user to provide valid credentials in `.env`).
