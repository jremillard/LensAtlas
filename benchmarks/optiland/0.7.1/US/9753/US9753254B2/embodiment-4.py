"""US9753254B2/embodiment-4: telephoto lens, 4 elements, 9.76 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.76 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.949, 1.763, (1.544, 55.9)),  # 1
    (-7.409, 0.147, None),
    (INF, 0.205, None),  # 3: stop
    (-2.194, 0.25, (1.639, 23.5)),
    (9.217, 2.345, None),  # 5
    (-8.927, 0.709, (1.639, 23.5)),
    (-1.991, 0.05, None),
    (-3.383, 0.25, (1.544, 55.9)),
    (2.218, 0.42, None),
    (INF, 0.5, (1.517, 64.2)),  # 10
    (INF, 0.856, None),
]

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753254B2/embodiment-4")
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
