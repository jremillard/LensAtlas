"""US4792215A/example-3: camera lens, 7 elements, 36 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 36 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (93.72, 1.98, (1.834, 37.2)),  # 1
    (28.7, 4.24, None),
    (69.12, 1.88, (1.8061, 40.9)),
    (33.15, 2.95, None),
    (31.885, 5.37, (1.80518, 25.4)),  # 5
    (89.072, 40.341, None),
    (INF, 0.77, None),  # 7: stop
    (39.6, 3.5, (1.744, 44.7)),
    (-132.321, 0.1, None),
    (21.2, 4.04, (1.65844, 50.9)),  # 10
    (193.485, 0.64, None),
    (-206.849, 6.04, (1.80518, 25.4)),
    (16.57, 6.7, None),
    (-92.459, 2.23, (1.58144, 40.8)),
    (-28.475, 42.3869, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4792215A/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
