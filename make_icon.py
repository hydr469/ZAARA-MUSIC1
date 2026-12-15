from PIL import Image, ImageDraw, ImageFont
import os

def create_quest_icon():
    size = (512, 512)
    color = "#5865F2"  # Discord Blurple
    icon_img = Image.new('RGB', size, color)
    draw = ImageDraw.Draw(icon_img)
    
    # Draw a white border/box effect for "Quest" feel
    draw.rectangle([40, 40, 472, 472], outline="white", width=10)
    
    # Add text "DQ" or "QUEST" - Using default font for simplicity
    draw.text((150, 200), "DQ", fill="white")
    
    icon_img.save("icon.png")

create_quest_icon()
print("Icon created successfully!")
