"""US4666260A/example-1: telephoto lens, 10 elements, 200 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 200 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.7, 4.5, (1.48749, 70.1)),  # 1
    (214.834, 0.5, None),
    (56.079, 9.96, (1.497, 81.6)),
    (-2002.939, 0.5, None),
    (42.778, 7.32, (1.497, 81.6)),  # 5
    (100.598, 2.82, None),
    (181.169, 2.8, (1.6134, 43.8)),
    (31.143, 12.41, None),
    (-59.122, 2.5, (1.61293, 37)),
    (-389.821, 3.68, (1.6968, 55.5)),  # 10
    (-98.827, 0.2, None),
    (147.652, 4.59, (1.734, 51.5)),
    (-226.517, 4.8, None),
    (INF, 2.73, None),  # 14: stop
    (-167.918, 2.5, (1.80518, 25.4)),  # 15
    (-77.836, 0.7, None),
    (-95.674, 5.5, (1.713, 53.8)),
    (54.994, 39.83, None),
    (95.94, 4.3, (1.51633, 64.1)),
    (-321.938, 76.8665, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4666260A/example-1")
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
