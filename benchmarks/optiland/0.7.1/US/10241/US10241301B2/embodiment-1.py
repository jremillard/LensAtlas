"""US10241301B2/embodiment-1: infrared lens, 7 elements, 2.1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.845  # um
STOP = 7
EPD = 2.1 / 2.8

ROWS = [  # radius, thickness, index at the wavelength
    (17.806, 0.8, 1.718),  # 1
    (2.158, 1.85, None),
    (3.752, 1.46, 1.657),
    (2.561, 0.27, None),
    (7.617, 1.13, 1.821),  # 5
    (INF, 0.15, None),
    (INF, 0.57, None),  # 7: stop
    (-33.649, 2.49, 1.79),
    (-3.867, 0.1, None),
    (5.235, 2.33, 1.668),  # 10
    (-3.59, 0.01, 1.503),
    (-3.585, 0.6, 1.821),
    (-24.476, 0.8, None),
    (INF, 0.3, 1.517),
    (INF, 2.139, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241301B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(glass) if glass else "air",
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
