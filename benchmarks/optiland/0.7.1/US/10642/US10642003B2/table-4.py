"""US10642003B2/table-4: camera lens, 7 elements, 4.76 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.76 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.71478323, 4.977, (2.001, 29.13)),  # 1
    (9.527614761, 13.737, None),
    (-14.88061107, 5.0, (2.001, 29.13)),
    (-20.42046946, 10.837, None),
    (182.4762997, 5.0, (1.847, 23.78)),  # 5
    (-46.71963608, 13.902, None),
    (INF, 0.85, None),  # 7: stop
    (28.60018103, 4.095, (1.834, 37.35)),
    (-35.08507586, 0.323, None),
    (18.25991342, 1.539, (1.609, 46.44)),  # 10
    (-36.99028878, 0.546, None),
    (-18.24574524, 5.0, (2.002, 19.32)),
    (15.33897192, 0.215, None),
    (16.13218937, 4.933, (1.517, 64.2)),
    (-11.24007, 8.664, None),  # 15
    (INF, 1.0, (1.517, 64.2)),
    (INF, 1.007, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10642003B2/table-4")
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
