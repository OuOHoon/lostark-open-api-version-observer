import os
import smtplib
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()

# Configuration
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
EMAIL_FROM = os.getenv("EMAIL_FROM")
EMAIL_TO = os.getenv("EMAIL_TO")
TARGET_URL = os.getenv("TARGET_URL", "https://developer-lostark.game.onstove.com/changelog")
VERSION_FILE = "version.txt"

def get_latest_version():
    """Fetches the changelog page and extracts the latest version."""
    try:
        response = requests.get(TARGET_URL)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Based on the markdown analysis, versions are in <h3> tags.
        # We'll look for the first <h3> tag that looks like a version (starts with 'V').
        for h3 in soup.find_all('h3'):
            text = h3.get_text(strip=True)
            if text.startswith('V') and '.' in text:
                return text
                
        return None
    except Exception as e:
        print(f"Error fetching version: {e}")
        return None

def load_current_version():
    """Loads the last known version from the file."""
    if not os.path.exists(VERSION_FILE):
        return None
    with open(VERSION_FILE, "r") as f:
        return f.read().strip()

def save_current_version(version):
    """Saves the new version to the file."""
    with open(VERSION_FILE, "w") as f:
        f.write(version)

def send_email(old_version, new_version):
    """Sends an HTML email notification."""
    if not SMTP_USER or not SMTP_PASSWORD:
        print("SMTP credentials not configured. Skipping email.")
        return

    subject = f"[Lost Ark API] Version Update: {new_version}"
    
    html_content = f"""
    <html>
    <body>
        <h2>Lost Ark API Version Update</h2>
        <p>A new version of the Lost Ark Open API has been detected.</p>
        <p><strong>Old Version:</strong> {old_version if old_version else 'None'}</p>
        <p><strong>New Version:</strong> <span style="color: green; font-weight: bold;">{new_version}</span></p>
        <p>Check the changelog here: <a href="{TARGET_URL}">{TARGET_URL}</a></p>
        <br>
        <p><em>This is an automated message from your version observer script.</em></p>
    </body>
    </html>
    """

    msg = MIMEMultipart()
    msg['From'] = EMAIL_FROM
    msg['To'] = EMAIL_TO
    msg['Subject'] = subject
    msg.attach(MIMEText(html_content, 'html'))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.sendmail(EMAIL_FROM, EMAIL_TO, msg.as_string())
        server.quit()
        print(f"Email sent successfully to {EMAIL_TO}")
    except Exception as e:
        print(f"Failed to send email: {e}")

def main():
    print(f"[{datetime.now()}] Checking for updates...")
    
    latest_version = get_latest_version()
    if not latest_version:
        print("Could not find any version information on the page.")
        return

    current_version = load_current_version()
    
    print(f"Latest Version: {latest_version}")
    print(f"Current Version: {current_version}")

    if latest_version != current_version:
        print("Version change detected!")
        send_email(current_version, latest_version)
        save_current_version(latest_version)
    else:
        print("No changes detected.")

if __name__ == "__main__":
    main()