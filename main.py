from get_image import random_image
from gen_cover import cover_art
from csv_database import update_csv
from get_mp3 import get_all_mp3_files
from concat_temp_mp3 import concat_temp_mp3
import os
import random
from config  import MP3_DIR

mp3files = get_all_mp3_files(r"D:\Chum\A Studio\Beats\My Beats")

mp3file = random.choice(mp3files)
mp3file_name = mp3file.split("\\")[-1].split(".")[0]
# print(mp3file.split("\\")[-1].split(".")[0])




def generate_cover():
    template = random_image()
    mp3files = get_all_mp3_files(MP3_DIR)

    mp3file = random.choice(mp3files)
    mp3file_name = mp3file.split("\\")[-1].split(".")[0]

    print(f"Selected MP3 file: {mp3file_name}")

    cover = cover_art(mp3file_name, template)

    concat_temp_mp3(mp3file, cover)

    
    # cover_art(name)
    return f"{mp3file_name}.jpg"


if __name__ == "__main__":
    generate_cover()