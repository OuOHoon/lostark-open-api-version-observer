# Lost Ark API Version Observer

This Python script monitors the [Lost Ark Open API Changelog](https://developer-lostark.game.onstove.com/changelog) for version updates. When a new version is detected, it sends an HTML email notification via Google SMTP.

## Prerequisites

-   Python 3.11+
-   A Google account with an App Password generated (for SMTP access).

## Installation

1.  **Clone the repository** (or download the files).
2.  **Set up a Virtual Environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Configure Environment**:
    -   Rename `.env.example` to `.env`.
    -   Edit `.env` and fill in your details:
        ```ini
        SMTP_USER=your_email@gmail.com
        SMTP_PASSWORD=your_app_password
        EMAIL_FROM=your_email@gmail.com
        EMAIL_TO=recipient_email@gmail.com
        ```
        *Note: For Gmail, you must use an [App Password](https://myaccount.google.com/apppasswords), not your regular password.*

## Usage

### Manual Run
Run the script manually to test:
```bash
python main.py
```
On the first run, it will detect the current version, save it to `version.txt`, and attempt to send an email (since it's "new" to the system).

### Automated Run (Crontab)
To run this script automatically (e.g., every hour), set up a cron job on your Ubuntu server.

1.  Open crontab:
    ```bash
    crontab -e
    ```
2.  Add a line to run the script every hour:
    ```bash
    0 * * * * cd /path/to/project && /path/to/project/venv/bin/python main.py >> /path/to/project/cron.log 2>&1
    ```
    *Replace `/path/to/project` with the actual absolute path to your project directory.*

## Files
-   `main.py`: The main logic script.
-   `requirements.txt`: Python dependencies.
-   `version.txt`: Stores the last detected version (created automatically).
-   `.env`: Configuration file (not committed to git).
