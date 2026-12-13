from PIL import Image, ImageDraw, ImageEnhance, ImageFont

CHARS = ".:-=+*#%@"
cut = Image.open("photo.png")
img = cut.convert("RGB")
w = 135
h = int(img.height / img.width*w*8/14)
img = img.resize((w, h))
img = ImageEnhance.Brightness(img).enhance(1.8)
gray = img.convert("L")

font = ImageFont.truetype("consolab.ttf", 14)
out = Image.new("RGB", (w*8, h*14), "black")
draw = ImageDraw.Draw(out)

for y in range(h):
    for x in range(w):
        b = gray.getpixel((x, y))
        rgb = img.getpixel((x, y))
        c = CHARS[min(len(CHARS) - 1, b * len(CHARS) // 256)]
        draw.text((x*8, y*14), c, fill=rgb, font=font)

out.save("color_ascii.png")
print("color_ascii.png", out.size, w*h, "characters")
