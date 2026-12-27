"""US8711492B2/embodiment-1: wide-angle lens, 6 elements, 3.48 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.48 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (120.582, 1.1, (1.697, 55.5)),  # 1
    (2.518, 1.205, None),
    (7.994, 2.939, (1.847, 23.8)),
    (9.529, 0.265, None),
    (INF, 0.059, None),  # 5: stop
    (-308.743, 2.73, (1.516, 64.1)),
    (-4.399, 0.1, None),
    (28.521, 1.998, (1.729, 54.7)),
    (-9.833, 0.07, None),
    (25.376, 0.6, (1.847, 23.8)),  # 10
    (5.638, 0.01, None),
    (5.638, 3.225, (1.729, 54.7)),
    (-15.157, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.5, None),  # 15
    (INF, 0.55, (1.517, 64.2)),
    (INF, 3.34, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8711492B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
