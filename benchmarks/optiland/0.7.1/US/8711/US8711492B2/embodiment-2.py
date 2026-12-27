"""US8711492B2/embodiment-2: wide-angle lens, 6 elements, 3.56 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.56 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-140.265, 1.29, (1.603, 60.6)),  # 1
    (2.531, 1.1, None),
    (8.194, 3.05, (1.847, 23.8)),
    (9.383, 0.27, None),
    (INF, 0.053, None),  # 5: stop
    (INF, 2.94, (1.729, 54.7)),
    (-4.788, 0.77, None),
    (18.419, 1.95, (1.729, 54.7)),
    (-13.421, 0.1, None),
    (41.196, 0.6, (1.847, 23.8)),  # 10
    (5.711, 0.01, None),
    (5.714, 3.13, (1.729, 54.7)),
    (-16.692, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.5, None),  # 15
    (INF, 0.55, (1.517, 64.2)),
    (INF, 2.816, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8711492B2/embodiment-2")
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
