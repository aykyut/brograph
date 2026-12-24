"""Inspect a PNG without modifying it. Usage: alpha_preview.py input.png new-preview.png"""
import sys
from PIL import Image

def inspect(source, output):
    with Image.open(source) as im:
        if im.format != 'PNG':
            raise ValueError('Expected PNG')
        size = im.size
        has_alpha = 'A' in im.getbands() or 'transparency' in im.info
        rgba = im if im.mode == 'RGBA' else im.convert('RGBA')
        low, high = rgba.getextrema()[3]
        rgba.thumbnail((300, 300), Image.Resampling.LANCZOS, reducing_gap=2)
        w, h = rgba.size
        pair = Image.new('RGB', (2*w, h), 'white')
        pair.paste('#121926', (w, 0, 2*w, h))
        for x in (0, w):
            pair.paste(rgba, (x, 0), rgba)
        with open(output, 'xb') as f:
            pair.save(f, format='PNG', compress_level=1)
        state = ('no alpha' if not has_alpha else 'opaque' if low == 255 else
                 'empty' if high == 0 else 'no clear pixels' if low else 'inspect edges')
        print(f'{size[0]}x{size[1]} alpha={low}..{high} {state}')

if __name__ == '__main__':
    inspect(*sys.argv[1:])
