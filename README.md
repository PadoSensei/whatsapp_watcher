# WhatsApp Voice Note Transcription Bot

This is a desktop utility that automates the process of transcribing WhatsApp voice notes and saving them to a dedicated chat for easy searching and reference.

It's designed for users who frequently receive important information via voice notes (like work instructions, family updates, or study notes) and want an organized, text-based log of them.

## Features

- **Automatic Detection:** Watches your computer's "Downloads" folder for newly downloaded WhatsApp voice notes.
- **AI-Powered Transcription:** Uses OpenAI's Whisper model to perform high-quality, local transcription of the audio.
- **Silent & Unobtrusive:** Runs as a background application with a system tray/menu bar icon, using a headless browser so it never interrupts your workflow.
- **User-Friendly:** Can be started with a global keyboard shortcut and is controlled via a simple "Start/Stop/Quit" menu.

## How It Works

1.  **Run the App:** The user starts the application, which places an icon in the system tray.
2.  **Start Watching:** The user clicks "Start Watching" from the icon's menu.
3.  **Download a Voice Note:** The user goes to WhatsApp Web and manually downloads any voice note.
4.  **Automation Triggered:** The script detects the new `.ogg` file in the Downloads folder.
5.  **Transcribe & Upload:** In the background, the script:
    - Transcribes the voice note to text.
    - Launches a headless browser.
    - Navigates to a pre-configured WhatsApp chat.
    - Uploads the original audio file.
    - Sends the transcribed text as a message.

## Setup & Installation

### Prerequisites

You must have **Google Chrome** installed on your system.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. Install Dependencies

It's highly recommended to use a Python virtual environment.

```bash
# Create and activate a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`

# Install required libraries
pip install -r requirements.txt
```

_(Note: You will need to create a `requirements.txt` file listing all the necessary libraries: `openai-whisper`, `selenium`, `watchdog`, `pystray`, `Pillow`)_

### 3. First-Time Login with WhatsApp

The first time you run the script, you need to link it to your WhatsApp account.

1.  Temporarily comment out the `--headless` line in `watcher_tray.py`.
2.  Run the script: `python watcher_tray.py`.
3.  A Chrome window will open with a QR code. Scan it with your phone to log in.
4.  Once logged in, close the script (`Ctrl+C` or via the tray icon).
5.  Uncomment the `--headless` line. Your session is now saved in the `chrome-data` folder.

### 4. Configuration

Open `watcher_tray.py` and configure the following variables at the top of the file:

- `WHATSAPP_CHAT_NAME`: Set this to the **exact name** of the chat where you want the transcriptions to be sent (e.g., `"My Notes"`). It is recommended to create a group with only yourself for this purpose.

## Usage

1.  Run the application:
    ```bash
    python watcher_tray.py
    ```
2.  An icon will appear in your system tray or menu bar.
3.  Right-click the icon and select **"Start Watching"**.
4.  Go to WhatsApp Web and download a voice note.
5.  The transcription and audio file will automatically appear in your designated chat.
6.  To stop the bot, right-click the icon and select **"Stop Watching"** or **"Quit"**.

_(Optional: Follow OS-specific guides to create a global keyboard shortcut to launch the script for easier access.)_

---
