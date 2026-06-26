from PIL import Image, ImageDraw, ImageFilter, ImageFont
from pathlib import Path
import random


ROOT = Path(__file__).resolve().parent


def font(size, bold=False):
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/calibrib.ttf" if bold else "C:/Windows/Fonts/calibri.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def rounded_rect(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def create_hero():
    w, h = 1920, 1180
    img = Image.new("RGB", (w, h), "#09213a")
    px = img.load()
    for y in range(h):
        for x in range(w):
            nx = x / w
            ny = y / h
            r = int(8 + 22 * nx + 8 * ny)
            g = int(31 + 36 * nx + 12 * ny)
            b = int(58 + 34 * nx + 20 * ny)
            px[x, y] = (r, g, b)

    draw = ImageDraw.Draw(img, "RGBA")

    # Cotonou/coastal grid lines, intentionally subtle.
    random.seed(9)
    for i in range(42):
        x = random.randint(0, w)
        y = random.randint(0, h)
        length = random.randint(220, 680)
        color = (123, 194, 185, random.randint(20, 48))
        draw.line((x, y, x + length, y - random.randint(40, 160)), fill=color, width=2)

    # Public building silhouette.
    base_y = 790
    draw.rectangle((1060, base_y, 1680, base_y + 40), fill=(226, 173, 83, 195))
    draw.rectangle((1115, base_y - 300, 1625, base_y), fill=(231, 238, 244, 32))
    for i in range(7):
        x = 1150 + i * 70
        draw.rectangle((x, base_y - 245, x + 34, base_y), fill=(255, 255, 255, 58))
    draw.polygon([(1085, base_y - 305), (1370, base_y - 450), (1655, base_y - 305)], fill=(226, 173, 83, 150))
    draw.rectangle((1050, base_y - 305, 1690, base_y - 280), fill=(226, 173, 83, 170))

    # Desk surface.
    draw.polygon([(0, 845), (1920, 690), (1920, 1180), (0, 1180)], fill=(5, 18, 31, 210))

    # Procurement dossier stack.
    for offset, fill in [(38, (202, 213, 225, 210)), (18, (230, 236, 240, 235)), (0, (255, 255, 255, 245))]:
        box = (1180 + offset, 735 + offset, 1765 + offset, 1065 + offset)
        rounded_rect(draw, box, 14, fill, (226, 173, 83, 100), 2)
    draw.rectangle((1220, 782, 1695, 825), fill=(11, 37, 69, 230))
    draw.text((1245, 790), "DOSSIER D'APPEL D'OFFRES", font=font(28, True), fill=(255, 255, 255, 235))
    for y in [865, 915, 965, 1015]:
        draw.rectangle((1245, y, 1600, y + 10), fill=(28, 92, 128, 160))
        draw.rectangle((1625, y - 9, 1695, y + 19), outline=(226, 173, 83, 170), width=3)

    # Seal.
    draw.ellipse((1450, 900, 1585, 1035), outline=(226, 173, 83, 190), width=8)
    draw.ellipse((1478, 928, 1557, 1007), outline=(226, 173, 83, 120), width=4)

    # Soft vignette and left readability layer.
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay, "RGBA")
    od.rectangle((0, 0, 1050, h), fill=(2, 15, 27, 128))
    od.rectangle((0, 0, w, h), outline=(0, 0, 0, 80), width=80)
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    img = img.filter(ImageFilter.UnsharpMask(radius=1, percent=105, threshold=3))
    img.save(ROOT / "procurex-hero.png", quality=94)


def create_panel():
    w, h = 1400, 960
    img = Image.new("RGB", (w, h), "#eef4f7")
    draw = ImageDraw.Draw(img, "RGBA")
    draw.rectangle((0, 0, w, 170), fill=(11, 37, 69, 245))
    draw.text((70, 58), "Tableau de bord marchés publics", font=font(44, True), fill=(255, 255, 255, 245))
    draw.text((72, 112), "Qualification client - Charge - Risque - Potentiel", font=font(24), fill=(204, 219, 231, 235))

    colors = ["#0b2545", "#2a7f77", "#a97821", "#425466"]
    labels = ["Potentiel", "Charge", "Risque", "Autonomie"]
    values = ["82", "68", "Moyen", "Fort"]
    for i, label in enumerate(labels):
        x = 70 + i * 315
        rounded_rect(draw, (x, 220, x + 260, 375), 12, (255, 255, 255, 245), (196, 211, 224, 255), 2)
        draw.text((x + 24, 245), label, font=font(22, True), fill=colors[i])
        draw.text((x + 24, 290), values[i], font=font(46, True), fill=colors[i])

    # Evaluation matrix.
    rounded_rect(draw, (70, 430, 1330, 805), 12, (255, 255, 255, 250), (191, 207, 222, 255), 2)
    draw.rectangle((70, 430, 1330, 500), fill=(225, 235, 245, 255))
    headers = ["Critère", "Faible", "Moyen", "Bon", "Observation"]
    xs = [100, 575, 735, 895, 1055]
    for x, head in zip(xs, headers):
        draw.text((x, 452), head, font=font(22, True), fill=(11, 37, 69, 255))
    rows = [
        ("Volume de soumissions", 3, "9 dossiers / an"),
        ("Maturité administrative", 2, "Pièces à structurer"),
        ("Complexité DAO", 3, "Bailleurs et multi-lots"),
        ("Suivi contractuel", 2, "Mensuel"),
    ]
    y = 525
    for idx, (name, mark, note) in enumerate(rows):
        if idx % 2:
            draw.rectangle((70, y - 12, 1330, y + 54), fill=(247, 250, 252, 255))
        draw.text((100, y), name, font=font(22), fill=(32, 43, 54, 255))
        for c in range(3):
            cx = 610 + c * 160
            if c + 1 == mark:
                draw.rectangle((cx - 22, y - 2, cx + 26, y + 38), fill=(42, 127, 119, 220))
            else:
                draw.rectangle((cx - 22, y - 2, cx + 26, y + 38), outline=(168, 186, 202, 255), width=3)
        draw.text((1055, y), note, font=font(20), fill=(66, 82, 98, 255))
        y += 72

    draw.rectangle((70, 850, 1330, 852), fill=(226, 173, 83, 255))
    draw.text((72, 875), "PROCUREX INTERNATIONAL CONSULTING - Cotonou", font=font(24, True), fill=(11, 37, 69, 255))
    img.save(ROOT / "procurex-dashboard.png", quality=94)


if __name__ == "__main__":
    create_hero()
    create_panel()
    print("assets generated")
