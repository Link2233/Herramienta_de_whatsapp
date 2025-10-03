import pandas as pd
import re
import os

# Extracts WhatsApp links from a local CSV file
def extract_links_from_local_csv(file_path: str, debug: bool = False) -> set:
    """
    Extracts WhatsApp group links from a manually downloaded CSV file.
    Returns a set of unique links.
    """
    link_pattern = re.compile(r"https://chat\.whatsapp\.com/\S+")
    unique_links = set()

    try:
        df = pd.read_csv(file_path)
        if debug:
            print(f"\n📄 Loaded '{file_path}' with {len(df)} rows")
            print("   Sample values:", df.astype(str).values.flatten()[:5])

        for cell in df.astype(str).values.flatten():
            found_links = link_pattern.findall(cell)
            unique_links.update(found_links)

    except Exception as error:
        print(f"⚠️ Could not process file '{file_path}': {error}")

    if debug:
        print(f"✅ Links found in '{file_path}': {len(unique_links)}")

    return unique_links

# Extracts links from all CSV files in the given folder
def extract_links_from_folder(folder_path: str, debug: bool = False) -> list:
    """
    Scans all CSV files in the folder and extracts WhatsApp links.
    Returns a combined list of unique links.
    """
    all_links = set()
    for filename in os.listdir(folder_path):
        if filename.lower().endswith(".csv"):
            file_path = os.path.join(folder_path, filename)
            links = extract_links_from_local_csv(file_path, debug=debug)
            all_links.update(links)

    if debug:
        print(f"\n🧮 Total unique links from all files: {len(all_links)}\n")

    return sorted(all_links)

# Saves the extracted links into a CSV file with initial status tracking
def save_links_with_status(links: list, output_path: str = "data/estado_enlaces.csv"):
    """
    Saves WhatsApp links with initial status 'Pending' and empty timestamp.
    """
    dataframe = pd.DataFrame({
        "Link": links,
        "Status": ["Pending"] * len(links),
        "Last Checked": ["" for _ in links]
    })
    dataframe.to_csv(output_path, index=False)
    print(f"{len(links)} unique links saved to {output_path}")