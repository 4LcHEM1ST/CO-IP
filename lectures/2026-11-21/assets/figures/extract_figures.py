"""Extract the six original diagram regions, preserving the scanned artwork."""
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'source.pdf'
# Page index and (left, top, right, bottom), as fractions of the source page.
REGIONS = [
    (2, (.60, .75, .94, .87), '01-neighbourhood'),
    (3, (.48, .475, .94, .59), '02-four-radii'),
    (4, (.16, .125, .65, .27), '03-draft-partition'),
    (4, (.14, .34, .67, .49), '04-outer-partition'),
    (5, (.10, .11, .51, .215), '05-inner-partition'),
    (5, (.13, .65, .55, .785), '06-two-layers'),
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
