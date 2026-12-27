"""US12736801B2/embodiment-7: camera lens, 5 elements, 2.953 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.953 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.54256617, 1.574, (1.6935, 53.38)),  # 1
    (2.970254901, 2.836, None),
    (5.013929747, 2.354, (1.84666, 23.78)),
    (2.810691193, 1.374, None),
    (INF, 0.0, None),  # 5: stop
    (8.165908775, 4.0, (1.744, 44.9)),
    (-4.694112262, 0.025, None),
    (10.0339955, 2.423, (1.618, 63.39)),
    (-3.217581268, 0.0, None),
    (-3.217581268, 0.4, (1.92286, 20.88)),  # 10
    (-8.059176865, 0.711, None),
    (INF, 0.7, (1.5174, 64.2)),
    (INF, 3.674, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12736801B2/embodiment-7")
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
