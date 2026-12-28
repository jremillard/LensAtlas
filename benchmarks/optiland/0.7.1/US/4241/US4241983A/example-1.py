"""US4241983A/example-1: telephoto lens, 6 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.936, 3.7, (1.43387, 95.1)),  # 1
    (-38.78, 3.13, None),
    (-32.562, 1.1, (1.7859, 44.2)),
    (-202.835, 3.92, None),
    (38.098, 2.6, (1.497, 81.6)),  # 5
    (-82.648, 9.33, None),
    (INF, 8.0, None),  # 7: stop
    (10.555, 1.0, (1.58913, 61.1)),
    (9.509, 2.54, None),
    (44.376, 1.1, (1.7552, 27.5)),  # 10
    (286.858, 0.6, (1.713, 53.9)),
    (21.058, 45.7268, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4241983A/example-1")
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
