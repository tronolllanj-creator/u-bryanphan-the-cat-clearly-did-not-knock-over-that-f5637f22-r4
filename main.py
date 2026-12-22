# -*- coding: utf-8 -*-
import os
import sys
from PIL import Image, ImageDraw

def create_image():
    width, height = 1024, 1024
    img = Image.new('RGB', (width, height), '#FFF5EB')
    draw = ImageDraw.Draw(img)

    # Colors
    c_wall = '#F4E3D0'
    c_frame_bg = '#E6CFC2'
    c_frame_border = '#5C3A21'
    c_table = '#C88A52'
    c_table_top = '#E0A86D'
    c_cat_orange = '#E88B3C'
    c_cat_stripe = '#C26A20'
    c_cat_belly = '#FDF0E2'
    c_outline = '#3D2314'
    c_pink = '#FFA8B6'
    c_white = '#FFFFFF'
    c_eye_dark = '#2A1810'
    c_mug_teal = '#2FA499'
    c_mug_rim = '#55C4B8'
    c_coffee = '#6F3E18'
    c_coffee_splash = '#8C4D20'
    c_shadow = '#D6B8A2'
    c_steam = '#FFFFFF'

    # 1. Background Wall & Window Frame
    draw.rectangle([0, 0, 1024, 700], fill=c_wall)
    # Window frame high up
    draw.rectangle([700, 80, 940, 280], fill=c_frame_bg, outline=c_frame_border, width=6)
    draw.line([820, 80, 820, 280], fill=c_frame_border, width=6)
    draw.line([700, 180, 940, 180], fill=c_frame_border, width=6)

    # Wooden Tabletop band across lower third (y: 650 to 1024)
    draw.rectangle([0, 680, 1024, 1024], fill=c_table, outline=c_outline, width=8)
    draw.rectangle([0, 680, 1024, 710], fill=c_table_top)

    # Shadows on tabletop
    draw.ellipse([200, 850, 580, 930], fill=c_shadow)
    draw.ellipse([550, 890, 980, 970], fill=c_shadow)

    # 2. Cat Tail (orange band around left/base only)
    # Tail curled around base left
    draw.arc([150, 750, 320, 900], start=40, end=240, fill=c_cat_orange, width=32)
    draw.arc([150, 750, 320, 900], start=40, end=240, fill=c_outline, width=8)
    # Tail orange base band specifically
    draw.rectangle([180, 820, 210, 870], fill=c_cat_stripe)

    # 3. Cat Body & Belly
    draw.ellipse([230, 620, 550, 910], fill=c_cat_orange, outline=c_outline, width=8)
    draw.ellipse([270, 710, 470, 880], fill=c_cat_belly) # Lighter belly

    # Cat Stripes on body
    draw.line([300, 660, 330, 700], fill=c_cat_stripe, width=8)
    draw.line([290, 700, 320, 740], fill=c_cat_stripe, width=8)
    draw.line([310, 750, 340, 790], fill=c_cat_stripe, width=8)

    # 4. Cat Ears (big triangles bases overlapping head drawn before head)
    # Left Ear
    draw.polygon([(260, 360), (220, 170), (370, 270)], fill=c_cat_orange, outline=c_outline)
    draw.polygon([(280, 330), (250, 210), (340, 270)], fill=c_pink)
    # Right Ear
    draw.polygon([(540, 360), (580, 170), (430, 270)], fill=c_cat_orange, outline=c_outline)
    draw.polygon([(520, 330), (550, 210), (460, 270)], fill=c_pink)

    # 5. Cat Head centre (400, 470) radius 175
    draw.ellipse([400-175, 470-175, 400+175, 470+175], fill=c_cat_orange, outline=c_outline, width=8)

    # Head markings/stripes
    draw.line([370, 310, 430, 310], fill=c_cat_stripe, width=8)

    # Huge white eyes, pupils offset up-left with highlights
    # Left Eye
    draw.ellipse([305, 395, 395, 495], fill=c_white, outline=c_outline, width=6)
    draw.ellipse([345, 420, 385, 470], fill=c_eye_dark)
    draw.ellipse([355, 428, 368, 442], fill=c_white)
    # Right Eye
    draw.ellipse([405, 395, 495, 495], fill=c_white, outline=c_outline, width=6)
    draw.ellipse([445, 420, 485, 470], fill=c_eye_dark)
    draw.ellipse([455, 428, 468, 442], fill=c_white)

    # Pink oval nose 44x30 at center around (400, 520)
    draw.ellipse([400-22, 520-15, 400+22, 520+15], fill=c_pink, outline=c_outline, width=5)

    # Flat deadpan mouth
    draw.line([400, 535, 400, 565], fill=c_outline, width=5)
    draw.line([375, 565, 425, 565], fill=c_outline, width=5)

    # Whiskers fanning diagonally
    # Left whiskers
    draw.line([280, 520, 350, 535], fill=c_outline, width=4)
    draw.line([275, 550, 345, 550], fill=c_outline, width=4)
    draw.line([280, 580, 350, 565], fill=c_outline, width=4)
    # Right whiskers
    draw.line([520, 520, 450, 535], fill=c_outline, width=4)
    draw.line([525, 550, 455, 550], fill=c_outline, width=4)
    draw.line([520, 580, 450, 565], fill=c_outline, width=4)

    # Neat paws & toe beans
    # Left paw (resting)
    draw.ellipse([300, 835, 380, 900], fill=c_cat_orange, outline=c_outline, width=6)
    draw.ellipse([315, 870, 330, 888], fill=c_pink)
    draw.ellipse([335, 875, 350, 893], fill=c_pink)
    draw.ellipse([355, 870, 370, 888], fill=c_pink)

    # Right paw (raised with coffee droplet)
    draw.ellipse([430, 750, 490, 830], fill=c_cat_orange, outline=c_outline, width=6)
    draw.ellipse([442, 805, 457, 820], fill=c_pink)
    draw.ellipse([462, 810, 477, 825], fill=c_pink)
    draw.ellipse([482, 805, 497, 820], fill=c_pink)

    # Coffee droplet on raised paw
    draw.ellipse([465, 725, 485, 745], fill=c_coffee, outline=c_outline, width=3)

    # 6. Mug fully visible right: teal rounded-rect body x 670-930 y 650-815
    draw.rounded_rectangle([670, 650, 930, 815], radius=35, fill=c_mug_teal, outline=c_outline, width=8)

    # White polka dots on mug
    dot_color = '#FFFFFF'
    draw.ellipse([710, 680, 740, 710], fill=dot_color)
    draw.ellipse([800, 670, 830, 700], fill=dot_color)
    draw.ellipse([870, 720, 900, 750], fill=dot_color)
    draw.ellipse([740, 750, 770, 780], fill=dot_color)
    draw.ellipse([830, 760, 860, 790], fill=dot_color)

    # Handle arc on top near right end (Mug is tipped on side, handle points up/right)
    draw.arc([880, 630, 970, 750], start=270, end=90, fill=c_outline, width=12)
    draw.arc([890, 642, 960, 738], start=270, end=90, fill=c_mug_teal, width=8)

    # Pale mouth ellipse x 630-700 y 645-820 drawn AFTER body with dark coffee inside
    draw.ellipse([630, 645, 700, 820], fill=c_mug_rim, outline=c_outline, width=8)
    draw.ellipse([650, 665, 685, 800], fill=c_coffee)

    # 7. Brown stream from mouth to glossy puddle ellipse x 570-960 y 835-930
    draw.polygon([(660, 710), (660, 770), (590, 870), (560, 840)], fill=c_coffee)
    # Stream outlines
    draw.line([660, 710, 560, 840], fill=c_outline, width=6)
    draw.line([660, 770, 590, 870], fill=c_outline, width=6)

    # Glossy puddle ellipse
    draw.ellipse([570, 835, 960, 930], fill=c_coffee, outline=c_outline, width=8)
    # Puddle glossy highlight
    draw.ellipse([620, 855, 780, 895], fill=c_coffee_splash)

    # Splash droplets
    draw.ellipse([510, 850, 535, 875], fill=c_coffee, outline=c_outline, width=4)
    draw.ellipse([540, 810, 558, 828], fill=c_coffee, outline=c_outline, width=4)
    draw.ellipse([930, 820, 955, 845], fill=c_coffee, outline=c_outline, width=4)

    # 8. Two pale steam curls above mug
    draw.arc([640, 520, 680, 620], start=0, end=180, fill=c_steam, width=6)
    draw.arc([660, 490, 700, 590], start=180, end=360, fill=c_steam, width=6)
    draw.arc([690, 530, 730, 630], start=0, end=180, fill=c_steam, width=6)

    return img

def main():
    img = create_image()
    if img.size != (1024, 1024):
        raise ValueError(f"Invalid image size: {img.size}")

    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir.rstrip('/')}/entry.png"
    
    img.save(out_path, 'PNG')
    
    # Best-effort also write to /output/entry.png if out_dir != /output
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            img.save('/output/entry.png', 'PNG')
        except Exception:
            pass

    size_bytes = os.path.getsize(out_path)
    print(f"{out_path} ({size_bytes} bytes)")

if __name__ == '__main__':
    main()
