import os
from pathlib import Path

def get_all_mp3_files(root_path):
    """
    Get all MP3 files from a path including subdirectories
    """
    mp3_files = []
    
    # Check if path exists
    if not os.path.exists(root_path):
        print(f"Path does not exist: {root_path}")
        return mp3_files
    
    # Walk through all directories and subdirectories
    for root, dirs, files in os.walk(root_path):
        for file in files:
            if file.lower().endswith('.mp3'):
                full_path = os.path.join(root, file)
                mp3_files.append(full_path)
    
    return mp3_files

if __name__ == "__main__":
    # Path to search for MP3 files
    path = r"D:\My Beats"
    
    # Get all MP3 files
    mp3_files = get_all_mp3_files(path)
    
    # Print results
    print(f"Found {len(mp3_files)} MP3 files:")
    for mp3_file in mp3_files:
        print(mp3_file)

    # print(get_all_mp3_files(path))

