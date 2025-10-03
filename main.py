# Main script that processes all CSV files in 'csv_manual/' folder
# and extracts WhatsApp group links for status tracking.

from utils.sheets import extract_links_from_folder, save_links_with_status
import os

# Ensures the data folder exists before saving output
def ensure_data_folder_exists():
    """
    Creates the 'data' folder if it doesn't exist.
    """
    if not os.path.exists("data"):
        os.makedirs("data")

# Runs the full extraction and saving process from all CSVs
def run_batch_csv_extraction():
    """
    Scans all CSV files in 'csv_manual/', extracts WhatsApp links,
    and saves them with initial status.
    """
    folder_path = "csv_manual"
    print(f"\n📁 Scanning folder: {folder_path}")

    if not os.path.exists(folder_path):
        print("⚠️ Folder 'csv_manual/' not found. Please create it and add your CSV files.")
        return

    links = extract_links_from_folder(folder_path, debug=True)

    if not links:
        print("No valid WhatsApp links found in any file.")
        return

    ensure_data_folder_exists()
    save_links_with_status(links)

    print("\n✅ Extraction complete.")
    print(f"Total links saved: {len(links)}")

if __name__ == "__main__":
    run_batch_csv_extraction()