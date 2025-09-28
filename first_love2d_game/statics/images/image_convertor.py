import cairosvg
from pathlib import Path

base_path = Path.cwd()
svg_list = list(base_path.glob("*.svg"))

for svg in svg_list:
    input_file = str(svg)
    output_file = input_file.replace(".svg", ".png")
    cairosvg.svg2png(url=r"{input_file}", write_to=output_file)
