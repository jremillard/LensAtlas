"""US11314043B2/embodiment-1: camera lens, 6 elements, 2.415 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.415 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.87, 0.74, (1.7, 56.4)),  # 1
    (3.36, 2.98, None),
    (-15.42, 0.73, (1.52, 64.2)),
    (4.61, 1.32, None),
    (7.96, 1.46, (1.85, 32.2)),  # 5
    (-21.91, 3.48, None),
    (INF, 1.06, None),  # 7: stop
    (19.23, 1.78, (1.7, 55.4)),
    (-3.0, 0.6, (1.92, 20.9)),
    (-7.01, 0.11, None),  # 10
    (9.95, 1.08, (1.84, 43.1)),
    (-45.25, 0.0, None),
    (INF, 0.4, (1.52, 64.2)),
    (INF, 4.94, None),
    (INF, 0.4, (1.52, 64.2)),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11314043B2/embodiment-1")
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
