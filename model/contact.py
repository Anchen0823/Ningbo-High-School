"""Bake a linear, ground-plane ambient occlusion texture from Blender footprints.

Run with system Python (NumPy and Pillow): python model/contact.py
Each JSON entry is [height_in_metres, [[x, y], ...]] in Blender world coordinates.
Sample the PNG as linear data, with UV = ((x + 360) / 512, (y + 190) / 512)
when the texture loader flips the image vertically.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter


ROOT = Path(__file__).resolve().parents[1]
LEFT, TOP, SPAN = -360, 322, 512
SIZE, SAMPLES = 2048, 4
PIXELS_PER_M = SIZE / SPAN
HEIGHT_STEPS_PER_M = 8


def height_map(footprints):
    """Rasterize the highest surface at each sample, independent of input order."""
    size = SIZE * SAMPLES
    scale = PIXELS_PER_M * SAMPLES
    raster = Image.new('L', (size, size))
    draw = ImageDraw.Draw(raster)
    for height, points in sorted(footprints, key=lambda item: item[0]):
        if height <= 0.25 or len(points) < 3:
            continue
        pixels = [(round((x - LEFT) * scale), round((TOP - y) * scale))
                  for x, y in points]
        draw.polygon(pixels, fill=min(255, round(height * HEIGHT_STEPS_PER_M)))
    return raster.resize((SIZE, SIZE), Image.Resampling.BOX)


def bake(footprints):
    heights = height_map(footprints)
    h = np.arange(256, dtype=np.float32) / HEIGHT_STEPS_PER_M
    # Low and medium surfaces (including crowns) admit more ambient light.
    # The transition to opaque, multi-storey blocks is deliberately gradual.
    t = np.clip((h - 6) / 7, 0, 1)
    opacity = 0.50 * (1 - np.exp(-h / 2.7)) + 0.50 * t * t * (3 - 2 * t)

    occlusion = np.zeros((SIZE, SIZE), dtype=np.float32)
    # Near contact fades quickly. Only tall silhouettes contribute much
    # to the broad shadow in a courtyard or between parallel buildings.
    for radius, weight in [(0.42, 0.34), (1.5, 0.29), (4.6, 0.29), (11, 0.24)]:
        response = opacity * np.minimum(1, h / (1.25 * radius))
        layer = heights.point(np.rint(response * 255).astype(np.uint8).tolist())
        soft = layer.filter(ImageFilter.GaussianBlur(radius * PIXELS_PER_M))
        occlusion += np.asarray(soft, dtype=np.float32) * (weight / 255)

    # Linear transmission, with a floor for deep corners and overlapping roofs.
    light = np.maximum(0.38, 1 - occlusion)
    return Image.fromarray(np.rint(light * 255).astype(np.uint8))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=ROOT / 'output/height.json')
    parser.add_argument('--output', type=Path, default=ROOT / 'public/contact.png')
    args = parser.parse_args()
    footprints = json.loads(args.input.read_text(encoding='utf-8-sig'))
    image = bake(footprints)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    image.save(args.output, format='PNG', optimize=True)
    print(f'{args.output}  {SIZE}x{SIZE}  {len(footprints)} polygons  '
          f'linear 8-bit range {image.getextrema()}')


if __name__ == '__main__':
    main()
