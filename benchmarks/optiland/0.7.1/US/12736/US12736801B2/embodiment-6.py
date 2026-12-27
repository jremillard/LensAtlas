"""US12736801B2/embodiment-6: camera lens, 5 elements, 2.984 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.984 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.55221896, 1.574, (1.6935, 53.38)),  # 1
    (2.970254901, 2.836, None),
    (4.725808986, 2.119, (1.84666, 23.78)),
    (2.810691193, 1.374, None),
    (INF, 0.0, None),  # 5: stop
    (7.858131568, 4.0, (1.744, 44.9)),
    (-4.792874398, 0.102, None),
    (11.10636585, 2.609, (1.618, 63.39)),
    (-3.152949082, 0.0, None),
    (-3.152949082, 0.4, (1.92286, 20.88)),  # 10
    (-7.939515111, 0.763, None),
    (INF, 0.7, (1.5174, 64.2)),
    (INF, 3.726, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12736801B2/embodiment-6")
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
