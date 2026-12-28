"""US4807983A/example-1: camera lens, 8 elements, 51 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (246.54, 2.2, (1.72, 50.2)),  # 1
    (-81.01, 0.15, None),
    (22.17, 2.85, (1.7859, 44.2)),
    (58.52, 0.99, None),
    (-602.47, 1.46, (1.60342, 38)),  # 5
    (18.25, 6.05, None),
    (INF, 3.0, None),  # 7: stop
    (-15.31, 2.52, (1.68893, 31.1)),
    (-139.71, 3.5, (1.713, 53.8)),
    (-19.65, 0.15, None),  # 10
    (330.52, 2.98, (1.7725, 49.6)),
    (-39.86, 0.88, None),
    (47.67, 1.6, (1.51633, 64.1)),
    (32.3, 4.15, None),
    (325.73, 1.8, (1.48749, 70.2)),  # 15
    (-768.13, 38.4629, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4807983A/example-1")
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
