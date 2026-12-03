"""Extract the four original diagram regions, preserving the scanned artwork."""
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'source.pdf'
# Page index and (left, top, right, bottom), as fractions of the source page.
REGIONS = [
    (0, (.18, .205, .665, .291), '01-many-layers'),
    (1, (.095, .073, .525, .152), '02-separated-layers'),
    (3, (.62, .505, .91, .725), '03-reflection'),
    (4, (.225, .10, .665, .252), '04-toeplitz'),
]
for index, (left, top, right, bottom), name in REGIONS:
    page = PdfReader(SOURCE).pages[index]
    width, height = float(page.mediabox.width), float(page.mediabox.height)
    bounds = RectangleObject((left*width, (1-bottom)*height, right*width, (1-top)*height))
    page.cropbox = bounds
    page.mediabox = bounds
    writer = PdfWriter()
    writer.add_page(page)
    with (HERE / (name + '.pdf')).open('wb') as dest:
        writer.write(dest)
