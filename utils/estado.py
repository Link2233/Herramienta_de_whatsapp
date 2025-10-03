import pandas as pd
import webbrowser
import time
import os

CSV_PATH = "data/estado_enlaces.csv"

def load_pending_links(csv_path: str) -> pd.DataFrame:
    """
    Loads the CSV and returns only rows with status 'Pending'.
    """
    df = pd.read_csv(csv_path)
    pending_df = df[df["Status"].str.lower() == "pending"].copy()
    return pending_df

def update_link_status(df: pd.DataFrame, index: int, status: str, note: str = ""):
    """
    Updates the status and timestamp of a specific link.
    """
    df.at[index, "Status"] = status
    df.at[index, "Last Checked"] = pd.Timestamp.now().strftime("%Y-%m-%d %H:%M")
    if "Notes" in df.columns:
        df.at[index, "Notes"] = note

def ensure_notes_column(df: pd.DataFrame):
    """
    Adds a 'Notes' column if it doesn't exist.
    """
    if "Notes" not in df.columns:
        df["Notes"] = ""

def save_updated_csv(df: pd.DataFrame, csv_path: str):
    """
    Saves the updated DataFrame back to CSV.
    """
    df.to_csv(csv_path, index=False)
    print(f"\n✅ Updated CSV saved to {csv_path}")

def review_links():
    """
    Main loop to review each pending link manually.
    """
    if not os.path.exists(CSV_PATH):
        print(f"⚠️ CSV file not found at {CSV_PATH}")
        return

    df = pd.read_csv(CSV_PATH)
    ensure_notes_column(df)
    pending_df = load_pending_links(CSV_PATH)

    if pending_df.empty:
        print("🎉 No pending links to review.")
        return

    print(f"\n🔍 Reviewing {len(pending_df)} pending links...\n")

    for i, row in pending_df.iterrows():
        link = row["Link"]
        print(f"\n🔗 Opening link {i+1}/{len(pending_df)}:\n{link}")
        webbrowser.open(link)
        time.sleep(3)  # Give time for browser to load

        status = input("Enter status (Joined / Request / Available / Invalid / Skip): ").strip()
        if status.lower() == "skip":
            continue

        note = input("Optional note: ").strip()
        update_link_status(df, i, status, note)
        save_updated_csv(df, CSV_PATH)

    print("\n✅ Review complete.")

if __name__ == "__main__":
    review_links()