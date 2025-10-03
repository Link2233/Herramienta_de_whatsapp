import pandas as pd
import webbrowser
import pyautogui
import time
import os

CSV_PATH = "data/estado_enlaces.csv"
BATCH_SIZE = 50
CLICK_DELAY = 7  # segundos entre clics para dar tiempo a cambiar de ventana

# Coordenadas calibradas por José Damian
JOIN_BUTTON = (823, 597)
OPEN_WHATSAPP = (941, 234)
CONFIRM_JOIN = (782, 580)

def load_pending_links(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    df = df[df["Status"].str.lower() == "pending"].copy()
    df.reset_index(drop=True, inplace=True)
    return df

def click_sequence():
    pyautogui.moveTo(JOIN_BUTTON[0], JOIN_BUTTON[1], duration=0.5)
    pyautogui.click()
    print("🖱️ Clicked 'Unirme al chat'")
    time.sleep(CLICK_DELAY)

    pyautogui.moveTo(OPEN_WHATSAPP[0], OPEN_WHATSAPP[1], duration=0.5)
    pyautogui.click()
    print("🖱️ Clicked 'Abrir WhatsApp'")
    time.sleep(CLICK_DELAY)

    pyautogui.moveTo(CONFIRM_JOIN[0], CONFIRM_JOIN[1], duration=0.5)
    pyautogui.click()
    print("🖱️ Clicked 'Unirse en WhatsApp Desktop'")
    time.sleep(CLICK_DELAY)

def process_batch():
    if not os.path.exists(CSV_PATH):
        print(f"⚠️ CSV file not found at {CSV_PATH}")
        return

    df = pd.read_csv(CSV_PATH)
    df["Notes"] = df.get("Notes", "")
    pending_df = load_pending_links(CSV_PATH)

    if pending_df.empty:
        print("🎉 No pending links to process.")
        return

    print(f"\n🚀 Processing batch of {BATCH_SIZE} links...\n")

    for i, row in pending_df.head(BATCH_SIZE).iterrows():
        link = row["Link"]
        print(f"\n🔗 Opening link {i+1}: {link}")
        webbrowser.open(link)
        time.sleep(CLICK_DELAY)  # tiempo para que cargue el navegador

        click_sequence()

        # Find original index in full DataFrame
        original_index = df[df["Link"] == link].index[0]
        df.drop(index=original_index, inplace=True)

        print(f"✅ Removed link from CSV: {link}")

        # Save updated CSV immediately
        df.to_csv(CSV_PATH, index=False)

    print("\n✅ Batch complete. CSV updated.")

if __name__ == "__main__":
    process_batch()