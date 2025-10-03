# combine the mp3 files and the templates to make a video
import os

from pathlib import Path
from io import BytesIO
import tempfile
from moviepy import AudioFileClip, ImageClip

BASEPATH = Path(__file__).parent

def concat_temp_mp3(mp3file, template, byte=False):
    mp3file = Path(mp3file)
    mp3file_name = str(mp3file).split("\\")[-1].split(".")[0]

    dl_path = BASEPATH / "outputs"

    # load the mp3 file
    mp3 = AudioFileClip(mp3file)  # Load the mp3 file
    print(f"Loaded mp3 file: {mp3file}")

    # load the template image it comes in either imagefile or bytesio
    if isinstance(template, BytesIO):
        image = ImageClip(template) # Load from BytesIO
        image = image.with_duration(mp3.duration)
        print("Loaded template from BytesIO")
    else:
        template = Path(template)
        image = ImageClip(str(template))  # Load from file path
        image = image.with_duration(mp3.duration)
        print(f"Loaded template from file: {template}")

    # set the audio of the image to the mp3 file
    video = image.with_audio(mp3)
    video = video.with_duration(mp3.duration)

    if byte:

        buffer = BytesIO()
        video.write_videofile(buffer, fps=24, codec="libx264", audio_codec="aac")
        buffer.seek(0)
        return buffer
    
    else:
        
        video = video.with_fps(24)
        video.write_videofile(dl_path / "videos" / f"{mp3file_name}.mp4", fps=24)



    # print(f"Using mp3 file: {mp3file}")

if __name__ == "__main__":
    mp3file = r"D:\2017.mp3"
    template = r"outputs/2017.png"
    concat_temp_mp3(mp3file, template)