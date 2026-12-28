"""US2012822A/example-1: camera lens, 5 elements, 1 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.2147, 0.0881, (1.6135, 59.4)),  # 1
    (3.107, 0.005, None),
    (0.7327, 0.0838, (1.6135, 59.4)),
    (1.1855, 0.005, None),
    (0.5042, 0.337, (1.6062, 59.8)),  # 5
    (-1.0516, 0.0339, (1.6945, 30.7)),
    (0.2903, 0.2174, None),
    (INF, 0.012, None),  # 8: stop
    (0.5939, 0.1372, (1.6135, 59.4)),
    (-1.9062, 0.3218, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2012822A/example-1")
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
