"""US10048466B2/embodiment-9: wide-angle lens, 7 elements, 2.77 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.77 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.353, 1.01, (1.729, 54.5)),  # 1
    (3.449, 3.02, None),
    (10.262, 0.95, (1.62, 60.3)),
    (3.377, 0.952, None),
    (6.622, 3.68, (1.847, 23.8)),  # 5
    (4.897, 0.25, None),
    (INF, 0.26, None),  # 7: stop
    (7.299, 2.9, (1.754, 52.3)),
    (-5.273, 1.48, None),
    (9.892, 3.61, (1.62, 60.3)),  # 10
    (-3.449, 0.01, (1.514, 38.8)),
    (-3.448, 0.6, (1.847, 23.8)),
    (-9.067, 0.5, None),
    (INF, 0.85, (1.517, 64.2)),
    (INF, 3.921, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10048466B2/embodiment-9")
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
