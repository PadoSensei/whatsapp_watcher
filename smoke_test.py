import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

# --- 1. SMOKETEST CONFIGURATION ---
CHROME_PROFILE_PATH = os.path.join(os.getcwd(), "chrome-data")
WHATSAPP_URL = "https://web.whatsapp.com/"
CHAT_NAME = "Testing" 
TEST_AUDIO_PATH = os.path.abspath("./downloads/edu.ogg")
TEST_TRANSCRIPT_TEXT = "This is the final smoketest. If you see the audio and this text, it is a complete success."

# --- 2. SETUP DRIVER ---
print("--- Starting Final Smoketest ---")
if not os.path.exists(TEST_AUDIO_PATH):
    print(f"[!] Error: Test file not found at {TEST_AUDIO_PATH}")
    exit()

options = Options()
options.add_argument(f"user-data-dir={CHROME_PROFILE_PATH}")
driver = webdriver.Chrome(service=Service(), options=options)
driver.get(WHATSAPP_URL)
wait = WebDriverWait(driver, 60)

# --- 3. RUN THE TEST ---
try:
    # --- Step 1: Find and open the target chat ---
    print(f"1. Searching for chat: '{CHAT_NAME}'")
    chat_xpath = f'//span[contains(@title, "{CHAT_NAME}")]'
    wait.until(EC.element_to_be_clickable((By.XPATH, chat_xpath))).click()
    print("   -> Chat opened successfully.")

    # --- Step 2: Click the 'Attach' button ---
    print("2. Clicking the 'Attach' button...")
    attach_button_xpath = '//div[@aria-label="Attach"]'
    wait.until(EC.element_to_be_clickable((By.XPATH, attach_button_xpath))).click()
    print("   -> Attach button clicked.")
    
    # --- Step 3: Find and use the file input ---
    print("3. Finding the hidden file input element...")
    document_input_xpath = '//input[@accept="*"]'
    file_input = wait.until(EC.presence_of_element_located((By.XPATH, document_input_xpath)))
    print("   -> Found file input.")

    print(f"4. Sending file path to input: {TEST_AUDIO_PATH}")
    file_input.send_keys(TEST_AUDIO_PATH)
    print("   -> File path sent.")

    # --- Step 4: Click the preview send button ---
    print("5. Clicking the 'Send' button in the preview window...")
    send_button_xpath = '//div[@aria-label="Send"]'
    wait.until(EC.element_to_be_clickable((By.XPATH, send_button_xpath))).click()
    print("   -> Audio file sent successfully.")
    
    time.sleep(2) # A small pause for stability

    # --- Step 5: Send the transcript text ---
    print("6. Finding the main message text box...")
    # THIS IS THE KEY CHANGE. We now look for the role and the start of the aria-label.
    message_box_xpath = '//div[@role="textbox"][starts-with(@aria-label, "Type to")]'
    message_box = wait.until(EC.element_to_be_clickable((By.XPATH, message_box_xpath)))
    print("   -> Message box found.")
    
    print("7. Sending the transcript text...")
    message_box.send_keys(TEST_TRANSCRIPT_TEXT)
    message_box.send_keys(Keys.ENTER)
    print("   -> Transcript sent successfully.")
    
    print("\n--- SMOKETEST PASSED! ALL STEPS COMPLETED ---")

except Exception as e:
    print("\n--- SMOKETEST FAILED ---")
    print(f"[!] An error occurred. Check the last successful step.")
    print(f"Error details: {e}")

finally:
    print("Closing browser in 10 seconds...")
    time.sleep(10)
    driver.quit()