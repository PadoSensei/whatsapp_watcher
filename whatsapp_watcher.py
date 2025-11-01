import os
import time
import whisper
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# --- Selenium Imports ---
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

# --- 1. CONFIGURATION ---
DOWNLOADS_PATH = str(Path.home() / "Downloads")
FILENAME_PREFIX = "WhatsApp Ptt " # Common prefix for voice notes from WhatsApp Web
WHATSAPP_CHAT_NAME = "Testing"    # <<< IMPORTANT: SET YOUR TARGET CHAT NAME HERE
CHROME_PROFILE_PATH = os.path.join(os.getcwd(), "chrome-data")
WHATSAPP_URL = "https://web.whatsapp.com/"

# --- 2. TRANSCRIPTION FUNCTION (Unchanged) ---
def transcribe_audio(file_path):
    print(f"Loading Whisper model...")
    model = whisper.load_model("base")
    print(f"Starting transcription for: {os.path.basename(file_path)}")
    result = model.transcribe(file_path, fp16=False)
    print("Transcription successful.")
    return result['text']

# --- 3. THE BATTLE-TESTED WHATSAPP UPLOADER ---
def upload_to_whatsapp(audio_path, transcript_text):
    """
    Launches Selenium, finds the target chat, and uploads the audio file
    and its transcription. This code is from our successful smoketest.
    """
    print("--- Starting WhatsApp Upload Process ---")
    
    options = Options()
    options.add_argument(f"user-data-dir={CHROME_PROFILE_PATH}")
    driver = webdriver.Chrome(service=Service(), options=options)
    driver.get(WHATSAPP_URL)
    wait = WebDriverWait(driver, 60)

    try:
        # Step 1: Find and open the target chat
        print(f"1. Searching for chat: '{WHATSAPP_CHAT_NAME}'")
        chat_xpath = f'//span[contains(@title, "{WHATSAPP_CHAT_NAME}")]'
        wait.until(EC.element_to_be_clickable((By.XPATH, chat_xpath))).click()
        print("   -> Chat opened.")

        # Step 2: Click the 'Attach' button
        print("2. Clicking 'Attach' button...")
        attach_button_xpath = '//div[@aria-label="Attach"]'
        wait.until(EC.element_to_be_clickable((By.XPATH, attach_button_xpath))).click()
        print("   -> Attach button clicked.")
        
        # Step 3: Find the file input and send the path
        print("3. Finding hidden file input...")
        document_input_xpath = '//input[@accept="*"]'
        file_input = wait.until(EC.presence_of_element_located((By.XPATH, document_input_xpath)))
        
        absolute_audio_path = os.path.abspath(audio_path)
        print(f"4. Sending file path: {absolute_audio_path}")
        file_input.send_keys(absolute_audio_path)
        print("   -> File path sent.")

        # Step 4: Click the preview send button
        print("5. Clicking 'Send' button in preview...")
        send_button_xpath = '//div[@aria-label="Send"]'
        wait.until(EC.element_to_be_clickable((By.XPATH, send_button_xpath))).click()
        print("   -> Audio file sent.")
        
        time.sleep(2) # Stability pause

        # Step 5: Send the transcript text
        print("6. Finding message box...")
        message_box_xpath = '//div[@role="textbox"][starts-with(@aria-label, "Type to")]'
        message_box = wait.until(EC.element_to_be_clickable((By.XPATH, message_box_xpath)))
        print("   -> Message box found.")
        
        print("7. Sending transcript...")
        message_box.send_keys(transcript_text)
        message_box.send_keys(Keys.ENTER)
        print("   -> Transcript sent.")
        
        print("\n--- UPLOAD PROCESS COMPLETED SUCCESSFULLY ---")

    except Exception as e:
        print(f"\n[!] An error occurred during WhatsApp automation: {e}")
    finally:
        print("Closing browser...")
        time.sleep(3)
        driver.quit()

# --- 4. THE WATCHDOG EVENT HANDLER (Unchanged) ---
class VoiceNoteHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        file_path = event.src_path
        filename = os.path.basename(file_path)

        if filename.startswith(FILENAME_PREFIX) and filename.endswith(".ogg"):
            print(f"\n[+] New voice note detected: {filename}")
            time.sleep(1) # Wait for file to be fully written
            try:
                transcribed_text = transcribe_audio(file_path)
                upload_to_whatsapp(file_path, transcribed_text)
            except Exception as e:
                print(f"[!] An error occurred in the main flow: {e}")

# --- 5. MAIN EXECUTION (Unchanged) ---
if __name__ == "__main__":
    print(f"--- WhatsApp Transcription Bot ---")
    print(f"Watching folder: {DOWNLOADS_PATH}")
    print(f"Looking for files starting with: '{FILENAME_PREFIX}'")
    print(f"Uploading results to chat: '{WHATSAPP_CHAT_NAME}'")
    print("\nBot is running. Press Ctrl+C to stop.")

    event_handler = VoiceNoteHandler()
    observer = Observer()
    observer.schedule(event_handler, DOWNLOADS_PATH, recursive=False)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\nBot stopped.")
    observer.join()