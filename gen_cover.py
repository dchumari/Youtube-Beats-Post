from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import requests
import random
from get_image import random_image
from io import BytesIO

def cover_art(name="2017",image_data=None):

    try:
        # Check if image_data is a BytesIO object
        if image_data is not None:
            # Load '_io.BytesIO' images
            template = Image.open(image_data)
        else:
            # add image from templates to background
            template = Image.open(f"templates/{name}.jpg")
    
    except Exception as e:
        print(f"Error loading template: {e}")
        # Fallback to a default template or create a blank image
        fallback_image = random_image()
        if fallback_image is None:
            # Use a default local image as final fallback
            fallback_image = "templates/default.jpg"  # Ensure this exists
        template = Image.open(fallback_image)
        print("Using fallback template.")

    # Load images
    background = Image.open("templates/background3.jpg")



    # crop the template to a square
    template_size = min(template.width, template.height)

    #  resize template 512px by 512px
    template = template.crop((0, 0, template_size, template_size))
    template = template.resize((512, 512), Image.Resampling.LANCZOS)

    # Add rounded corners to the template
    corner_radius = 30 # Adjust the radius as needed
    mask = Image.new("L", (template.width, template.height), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle([(0, 0), (template.width, template.height)], corner_radius, fill=255)
    template.putalpha(mask)
    enhancer = ImageEnhance.Sharpness(template)


    # add the template to the background from the center of x axis and 284px from top
    template_x = (background.width - template.width) // 2
    template_y = 203
    background.paste(template, (template_x, template_y), template if template.mode == 'RGBA' else None)


    # Add text below the template within the panel with padding same as image from left and right
    font_type = "fonts/Poppins-Bold.ttf"
    draw = ImageDraw.Draw(background)
    font = ImageFont.truetype(font_type, 59)
    text = name.upper()
    left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
    text_width = right - left
    text_x = ((background.width - template.width) // 2) + 20
    text_y = template_y + template.height + 25  # 40 pixels below the template
    draw.text((text_x, text_y), text, font=font, fill=(255, 255, 255))

    # Add "BY REVVY" text at the bottom right corner with 20px padding from right and bottom
    font = ImageFont.truetype(font_type, 37)
    by_text = "by Arqive"
    by_left, by_top, by_right, by_bottom = draw.textbbox((0, 0), by_text, font=font)
    by_text_width = by_right - by_left
    by_text_height = by_bottom - by_top
    by_text_x = ((background.width - template.width) // 2) + 20
    by_text_y = template_y + template.height + 40 + 60  # 20 pixels below the previous text
    draw.text((by_text_x, by_text_y), by_text, font=font, fill=(255, 255, 255))


    if image_data is None:
        background.save(f"outputs/{name}.png")
    else:
        buffer = BytesIO()
        background.save(buffer, format="JPEG")
        buffer.seek(0)
        return buffer

    print(f"Cover art saved as {name}.png")




if __name__ == "__main__":
    cover_art("2017")