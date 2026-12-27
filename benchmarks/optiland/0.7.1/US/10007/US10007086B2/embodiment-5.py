"""US10007086B2/embodiment-5: wide-angle lens, 10 elements, 3.79 mm, f/1.65. Optiland 0.7.1.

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
    (40.995, 0.8, (1.652, 58.5)),  # 1
    (2.97, 1.1, None),
    (20.068, 0.6, (1.648, 33.8)),
    (6.556, 0.01, (1.514, 38.8)),
    (6.564, 2.75, (1.923, 18.9)),  # 5
    (-19.242, 0.23, None),
    (INF, 0.1, None),  # 7: stop
    (16.577, 1.83, (1.804, 46.6)),
    (-5.398, 0.01, (1.514, 38.8)),
    (-5.402, 0.6, (1.959, 17.5)),  # 10
    (13.216, 0.36, None),
    (-26.451, 2.32, (1.804, 46.6)),
    (-5.584, 0.1, None),
    (37.512, 1.51, (1.804, 46.6)),
    (-14.223, 0.1, None),  # 15
    (6.463, 2.48, (1.697, 55.5)),
    (6.525, 1.5, None),
    (INF, 0.8, (1.517, 64.2)),
    (INF, 1.716, None),
]

ELEMENTS = {1: 1, 2: 3, 4: 5, 5: 8, 7: 10, 8: 12, 9: 14, 10: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007086B2/embodiment-5")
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
