"""
WhatsApp Auto-Reply Bot
------------------------
Watches a chosen WhatsApp contact's chat and auto-replies to their messages
using Google Gemini, writing responses in the style of a given persona.

Requirements:
    pip install pyautogui pyperclip google-genai python-dotenv

Setup:
    1. Create a .env file with: GEMINI_API_KEY=your_key_here
    2. Calibrate the screen coordinates in the CONFIG section below for
       your own screen resolution / WhatsApp Desktop window layout.
    3. Run: python main.py
"""

import os
import time
import pyautogui
import pyperclip
from google import genai
from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# CONFIG — calibrate these coordinates to your own screen before running.
# Right-click on your desktop -> use a tool like pyautogui.position() in a
# separate script to find the correct (x, y) for each element below.
# ---------------------------------------------------------------------------

WHATSAPP_ICON = (1434, 1058)   # WhatsApp Desktop icon in the taskbar
SEARCH_BOX = (424, 213)        # WhatsApp's search bar (top-left of the app)
CHAT_AREA = (1546, 687)        # A point inside the open chat's message area
MESSAGE_BOX = (932, 973)      # The text input box at the bottom of a chat

# Drag range used to highlight the latest messages in the open chat so they
# can be copied to the clipboard.
DRAG_START = (1805, 237)
DRAG_END = (1733, 950)

GEMINI_MODEL = "gemini-3.5-flash"
PERSONA_NAME = "Almaaz"

# ---------------------------------------------------------------------------
# SETUP
# ---------------------------------------------------------------------------

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    print("GEMINI_API_KEY not found. Add it to your .env file.")
    raise SystemExit(1)

client = genai.Client(api_key=GEMINI_API_KEY)

pyautogui.PAUSE = 0.2      # small delay between every pyautogui action
pyautogui.FAILSAFE = True  # move mouse to a screen corner to abort


# ---------------------------------------------------------------------------
# FUNCTIONS
# ---------------------------------------------------------------------------

def open_whatsapp():
    """Bring the WhatsApp Desktop window to the foreground."""
    print("Switching to WhatsApp...")
    pyautogui.click(*WHATSAPP_ICON)
    time.sleep(2)


def open_chat(contact_name: str):
    """
    Search for a contact by name and open their chat.

    Uses clipboard paste (rather than pyautogui.write) so names with
    spaces or non-ASCII characters are typed reliably.
    """
    pyautogui.click(*SEARCH_BOX)
    time.sleep(0.5)

    pyperclip.copy(contact_name)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(1)

    # Highlight and open the first search result.
    # Note : depending on your WhatsApp Desktop version, you may need to
    # replace this with a direct click on the first result's coordinates.
    pyautogui.press("down")
    pyautogui.press("enter")
    time.sleep(1)
    

def get_latest_messages() -> str:
    """
    Select and copy the most recent messages from the currently open chat.
    Returns the copied clipboard text, or an empty string on failure.
    """
    pyautogui.moveTo(*DRAG_START, duration=0.5)
    pyautogui.dragTo(*DRAG_END, duration=2, button="left")
    time.sleep(0.5)

    pyautogui.hotkey("ctrl", "c")
    time.sleep(1)

    try:
        return pyperclip.paste()
    except Exception:
        print("Error occurred while reading clipboard content.")
        return


def is_last_message_from_contact(clipboard_text: str, contact_name: str) -> bool:
    """
    Check whether the most recent message in the copied chat text came
    from the target contact (as opposed to a message we sent ourselves).

    WhatsApp labels each message block with a timestamp like
    "[HH:MM, DD/MM/2026]" followed by the sender's name. This splits on
    that marker and checks whether the contact's name appears after the
    final timestamp.

    Note : this depends on the current year being 2026 — update the split
    marker (or replace with a proper regex) when the year changes.
    """
    last_block = clipboard_text.strip().split("/2026]")[-1].lower()
    if contact_name in last_block:
        return True
    return False

def generate_reply(chat_text: str) -> str:
    """Ask Gemini to generate the next chat message as the persona's response."""
    prompt = f"""You are a person named {PERSONA_NAME} who speaks Hindi and English.
            You are from India and you are a coder.
            You Analyze the chat history below and respond like {PERSONA_NAME}.
            output should be the next chat response as {PERSONA_NAME}.

            Chat history : {chat_text}
            """
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
    )
    return response.text


def send_reply(message: str):
    """Paste the generated reply into the message box and send it."""
    pyperclip.copy(message)

    pyautogui.click(*MESSAGE_BOX)
    time.sleep(1)

    pyautogui.hotkey("ctrl", "v")
    time.sleep(1)

    pyautogui.press("enter")


def run_bot(contact_name: str):
    """Main monitoring loop: watch the chat and reply whenever a new
    message arrives from the target contact."""
    while True:
        chat_text = get_latest_messages()
        pyautogui.click(*CHAT_AREA)  # click back into the chat area
        time.sleep(1)

        # if not chat_text:
        #     continue

        # time.sleep

        if is_last_message_from_contact(chat_text, contact_name):
            try:
                reply = generate_reply(chat_text)
                send_reply(reply)
                time.sleep(1)
            except Exception as e:
                print("Gemini API Error:", e)
                break


# ---------------------------------------------------------------------------
# ENTRY POINT
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    contact_name = input("Enter the contact name to auto-reply to: ").strip().lower()
    open_whatsapp()
    open_chat(contact_name)

    try:
        run_bot(contact_name)
    except KeyboardInterrupt:
        print("\nStopped by user.")