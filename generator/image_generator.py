from PIL import Image, ImageDraw, ImageFont
from datetime import datetime
import textwrap, os

def create_mockup(path, size=(1080,1920), idea_title="Idea", inspired="A + B"):
    W,H = size
    im = Image.new("RGBA", size, (245,245,250))
    draw = ImageDraw.Draw(im)

    # Header bar
    draw.rectangle([0,0,W,120], fill=(40,44,52))
    # Title text
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 36)
        font_small = ImageFont.truetype("DejaVuSans.ttf", 20)
    except:
        font = ImageFont.load_default()
        font_small = ImageFont.load_default()
    draw.text((30,30), idea_title, font=font, fill=(255,255,255))
    draw.text((30,70), "Inspired from: " + inspired, font=font_small, fill=(200,200,200))

    # Game grid area
    margin = 40
    grid_top = 160
    grid_bottom = H - 300
    grid_left = margin
    grid_right = W - margin
    draw.rectangle([grid_left, grid_top, grid_right, grid_bottom], outline=(200,200,200), width=6, fill=(255,255,255))

    # Inside: draw a few stylized objects based on title words
    center_x = (grid_left+grid_right)//2
    center_y = (grid_top+grid_bottom)//2

    # Draw sample colored holes / buses / snakes / cars etc as circles/rectangles/lines
    title_lower = idea_title.lower()
    for i in range(5):
        x = grid_left + 80 + (i*160)
        y = grid_top + 120 + ((i%2)*200)
        if "hole" in title_lower or "drop" in title_lower or i%3==0:
            draw.ellipse([x-50,y-30,x+50,y+30], fill=(255 - i*30, 100 + i*20, 120 + i*10))
            draw.ellipse([x-15,y-10,x+15,y+10], fill=(30,30,30))
        elif "bus" in title_lower or "crowd" in title_lower:
            draw.rectangle([x-70,y-30,x+70,y+30], fill=(100 + i*20,150,200))
            for w in range(3):
                wx = x-50 + w*40
                draw.rectangle([wx, y-20, wx+30, y+10], fill=(255,255,255))
        else:
            draw.rectangle([x-40,y-40,x+40,y+40], fill=(120, 200 - i*10, 140 + i*10))
    # bottom UI panel
    panel_top = grid_bottom + 20
    draw.rectangle([0, panel_top, W, H], fill=(245,245,250))
    draw.rectangle([margin+10, panel_top+20, margin+220, panel_top+120], outline=(200,200,200), width=3)
    draw.text((margin+30, panel_top+40), "Time: 01:30", font=font_small, fill=(60,60,60))
    draw.text((margin+30, panel_top+70), "Slots: 5", font=font_small, fill=(60,60,60))
    draw.text((W-220, H-60), datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC"), font=font_small, fill=(180,180,180))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path)
    return path
