"""US10241301B2/embodiment-3: infrared lens, 7 elements, 2.03 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.845  # um
STOP = 7
EPD = 2.03 / 2.8

ROWS = [  # radius, thickness, index at the wavelength
    (12.718, 0.8, 1.718),  # 1
    (2.052, 1.8, None),
    (3.709, 1.46, 1.657),
    (2.172, 0.28, None),
    (8.726, 1.07, 1.821),  # 5
    (INF, 0.02, None),
    (INF, 0.02, None),  # 7: stop
    (INF, 3.0, 1.79),
    (-3.341, 0.82, None),
    (5.458, 2.3, 1.668),  # 10
    (-3.561, 0.01, 1.503),
    (-3.558, 0.6, 1.821),
    (-22.327, 0.8, None),
    (INF, 0.3, 1.517),
    (INF, 1.688, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241301B2/embodiment-3")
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
