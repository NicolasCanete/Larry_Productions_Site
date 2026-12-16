from pathlib import Path
from PIL import Image

source = Path(r"C:\Users\Usuario\Documents\Larry_Productions_Site")
gif_source = source / "Gifs _ Posibles"
media = Path(__file__).parent / "media"
media.mkdir(exist_ok=True)

# Keep the originals untouched. The web copies are resized, sampled and palette-optimized.
for index, original in enumerate(sorted(gif_source.glob("*.gif")), start=1):
    image = Image.open(original)
    step = 3 if image.n_frames > 300 else 2
    frames = []
    durations = []
    for frame_no in range(0, image.n_frames, step):
        image.seek(frame_no)
        frame = image.convert("RGB")
        frame.thumbnail((960, 540), Image.Resampling.LANCZOS)
        frame = frame.quantize(colors=96, method=Image.Quantize.MEDIANCUT)
        frames.append(frame)
        durations.append(max(20, int(image.info.get("duration", 70)) * step))
    target = media / f"larry-game-{index}.gif"
    frames[0].save(target, save_all=True, append_images=frames[1:], duration=durations, loop=0, optimize=True, disposal=2)
    print(target.name, target.stat().st_size)

# Convert the supplied white-background JPEG mark to a transparent PNG.
logo = Image.open(source / "Logo_Larry.jpeg").convert("RGBA")
pixels = []
for r, g, b, a in logo.getdata():
    if r > 238 and g > 238 and b > 238:
        pixels.append((r, g, b, 0))
    else:
        pixels.append((r, g, b, a))
logo.putdata(pixels)
logo.save(media / "logo-larry.png", optimize=True)
