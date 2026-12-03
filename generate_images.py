from pathlib import Path
from PIL import Image, ImageDraw
import random


# Output folder

BASE_DIR = Path(__file__).resolve().parent

IMAGE_DIR = BASE_DIR / "assets" / "images"

IMAGE_DIR.mkdir(parents=True, exist_ok=True)

random.seed(42)


# Create dining table background

def create_table():

    image = Image.new(
        "RGB",
        (1200, 900),
        "#9c6742"
    )

    draw = ImageDraw.Draw(image)

    for y in range(0, 900, 90):

        draw.line(
            (0, y, 1200, y),
            fill="#805132",
            width=5
        )

    return image


# Create a plate

def create_plate(draw):

    draw.ellipse(
        (220, 110, 980, 870),
        fill="#68452e"
    )

    draw.ellipse(
        (200, 80, 960, 840),
        fill="#fff9ed"
    )

    draw.ellipse(
        (240, 120, 920, 800),
        fill="#e9d8c1",
        outline="#bfa88c",
        width=5
    )

    draw.ellipse(
        (270, 150, 890, 770),
        fill="#fffaf0"
    )


# Biryani illustration

def create_biryani():

    image = create_table()

    draw = ImageDraw.Draw(image)

    create_plate(draw)

    draw.ellipse(
        (310, 190, 850, 730),
        fill="#c99645"
    )

    rice_colors = [
        "#fff0ba",
        "#eeb453",
        "#e1a237",
        "#f7d58b",
        "#fff6d6"
    ]

    for _ in range(2500):

        x = random.randint(320, 840)

        y = random.randint(200, 720)

        if ((x - 580) / 260) ** 2 + \
           ((y - 460) / 260) ** 2 <= 1:

            draw.ellipse(
                (x, y, x + 12, y + 5),
                fill=random.choice(rice_colors)
            )

    # Vegetables

    for _ in range(80):

        x = random.randint(340, 800)
        y = random.randint(220, 680)

        if (x - 580) ** 2 + \
           (y - 460) ** 2 < 220 ** 2:

            draw.ellipse(
                (x, y, x + 15, y + 15),
                fill=random.choice([
                    "#487c35",
                    "#e67e22",
                    "#9d4726"
                ])
            )

    # Garnish

    for _ in range(15):

        x = random.randint(450, 650)
        y = random.randint(350, 550)

        draw.ellipse(
            (x, y, x + 25, y + 12),
            fill="#34733b"
        )

    return image


# Paneer butter masala illustration

def create_paneer():

    image = create_table()

    draw = ImageDraw.Draw(image)

    create_plate(draw)

    draw.ellipse(
        (310, 190, 850, 730),
        fill="#c85e25"
    )

    draw.ellipse(
        (330, 210, 830, 710),
        fill="#e58b3c"
    )

    for x, y in [
        (420, 300),
        (550, 280),
        (680, 330),
        (370, 440),
        (500, 420),
        (650, 460),
        (450, 570),
        (590, 580)
    ]:

        draw.rounded_rectangle(
            (x, y, x + 90, y + 75),
            radius=10,
            fill="#fff1c8",
            outline="#c7a66d",
            width=4
        )

    # Cream decoration

    draw.arc(
        (400, 280, 760, 650),
        start=30,
        end=330,
        fill="#fff8dd",
        width=12
    )

    # Green garnish

    for _ in range(20):

        x = random.randint(440, 700)
        y = random.randint(320, 620)

        draw.ellipse(
            (x, y, x + 22, y + 9),
            fill="#367b35"
        )

    return image


# Masala dosa illustration

def create_dosa():

    image = create_table()

    draw = ImageDraw.Draw(image)

    create_plate(draw)

    # Folded dosa

    draw.polygon(
        [
            (320, 400),
            (770, 240),
            (900, 560),
            (450, 690)
        ],
        fill="#d99b44",
        outline="#9b5b1e",
        width=7
    )

    draw.polygon(
        [
            (320, 400),
            (770, 240),
            (820, 340),
            (450, 690)
        ],
        fill="#efbc64"
    )

    # Dosa texture

    for _ in range(500):

        x = random.randint(380, 810)
        y = random.randint(340, 600)

        if (
            0 <= (x - 320) * 290 -
            (y - 400) * 130 <= 109650
            and
            0 <= (y - 400) * 450 +
            (x - 320) * 160 <= 151300
        ):

            draw.ellipse(
                (x, y, x + 4, y + 4),
                fill="#b87a32"
            )

    # Chutney and sambar bowls

    for x, y, color in [
        (260, 160, "#f1ead0"),
        (870, 120, "#bd672b"),
        (900, 650, "#549052")
    ]:

        draw.ellipse(
            (x, y, x + 150, y + 150),
            fill="#e5d6c0",
            outline="#fffaf0",
            width=10
        )

        draw.ellipse(
            (x + 18, y + 18, x + 132, y + 132),
            fill=color
        )

    return image


# Restaurant interior illustration

def create_interior():

    image = Image.new(
        "RGB",
        (1200, 900),
        "#f5dec3"
    )

    draw = ImageDraw.Draw(image)

    # Floor

    draw.rectangle(
        (0, 580, 1200, 900),
        fill="#987052"
    )

    # Windows

    for x in [70, 430, 790]:

        draw.rounded_rectangle(
            (x, 60, x + 290, 410),
            radius=20,
            fill="#a8c7b0",
            outline="#704930",
            width=12
        )

        draw.line(
            (x + 145, 70, x + 145, 400),
            fill="#704930",
            width=8
        )

        draw.line(
            (x + 10, 230, x + 280, 230),
            fill="#704930",
            width=8
        )

    # Pendant lights

    for x in [250, 600, 950]:

        draw.line(
            (x, 0, x, 120),
            fill="#463128",
            width=5
        )

        draw.polygon(
            [
                (x - 65, 180),
                (x - 40, 115),
                (x + 40, 115),
                (x + 65, 180)
            ],
            fill="#a44525"
        )

        draw.ellipse(
            (x - 60, 165, x + 60, 185),
            fill="#ffd990"
        )

    # Dining tables and chairs

    for x in [250, 600, 950]:

        draw.rounded_rectangle(
            (x - 145, 500, x - 85, 735),
            radius=15,
            fill="#704930"
        )

        draw.rounded_rectangle(
            (x + 85, 500, x + 145, 735),
            radius=15,
            fill="#704930"
        )

        draw.rectangle(
            (x - 25, 630, x + 25, 820),
            fill="#55382a"
        )

        draw.ellipse(
            (x - 130, 540, x + 130, 690),
            fill="#ac7045",
            outline="#704930",
            width=8
        )

        for offset in [-60, 20]:

            draw.ellipse(
                (
                    x + offset,
                    580,
                    x + offset + 55,
                    625
                ),
                fill="#fff8e8"
            )

        draw.rectangle(
            (x - 8, 560, x + 8, 595),
            fill="#fff1c2"
        )

    return image


# Generate four normal-size images

biryani = create_biryani()
paneer = create_paneer()
dosa = create_dosa()
interior = create_interior()

images = {
    "biryani.jpg": biryani,
    "paneer.jpg": paneer,
    "dosa.jpg": dosa,
    "interior.jpg": interior
}

for filename, image in images.items():

    image.save(
        IMAGE_DIR / filename,
        quality=88,
        optimize=True
    )


# Generate hero image

hero_base = Image.new(
    "RGB",
    (1800, 1200),
    "#704930"
)

hero_base.paste(
    biryani.resize((900, 900)),
    (0, 150)
)

hero_base.paste(
    paneer.resize((900, 600)),
    (900, 0)
)

hero_base.paste(
    dosa.resize((900, 600)),
    (900, 600)
)

hero_base = hero_base.resize(
    (3600, 2400),
    Image.Resampling.LANCZOS
)

hero_path = IMAGE_DIR / "hero.jpg"


# Deliberately create a JPEG larger than 2 MB

noise = Image.effect_noise(
    hero_base.size,
    40
).convert("RGB")

for strength in [0.25, 0.40, 0.60, 0.80]:

    hero = Image.blend(
        hero_base,
        noise,
        strength
    )

    hero.save(
        hero_path,
        quality=100,
        subsampling=0
    )

    if hero_path.stat().st_size > 2 * 1024 * 1024:

        break


# Print generated file sizes

print("\nSpice Garden images generated!\n")

for image_path in sorted(IMAGE_DIR.glob("*.jpg")):

    size_mb = image_path.stat().st_size / (1024 * 1024)

    print(f"{image_path.name}: {size_mb:.2f} MB")


# Verify the intentional oversized image

if hero_path.stat().st_size > 2 * 1024 * 1024:

    print("\nPASS: Hero image is above 2 MB.")

else:

    print("\nWARNING: Hero image is below 2 MB.")