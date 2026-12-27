"""US10007086B2/embodiment-3: wide-angle lens, 10 elements, 3.79 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.79 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.268, 0.8, (1.678, 55.3)),  # 1
    (3.037, 1.2, None),
    (14.827, 0.6, (1.847, 23.8)),
    (6.614, 0.01, (1.514, 38.8)),
    (6.621, 2.72, (1.959, 17.5)),  # 5
    (-21.182, 0.3, None),
    (INF, 0.09, None),  # 7: stop
    (14.461, 1.83, (1.804, 46.6)),
    (-5.607, 0.01, (1.514, 38.8)),
    (-5.599, 0.6, (1.959, 17.5)),  # 10
    (12.369, 0.38, None),
    (-25.462, 2.29, (1.804, 46.6)),
    (-5.604, 0.1, None),
    (36.801, 1.53, (1.804, 46.6)),
    (-14.015, 0.1, None),  # 15
    (6.143, 2.45, (1.678, 55.3)),
    (6.118, 1.5, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.991, None),
]

ELEMENTS = {1: 1, 2: 3, 4: 5, 5: 8, 7: 10, 8: 12, 9: 14, 10: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007086B2/embodiment-3")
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
