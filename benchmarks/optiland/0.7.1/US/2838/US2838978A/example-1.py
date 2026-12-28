"""US2838978A/example-1: camera lens, 4 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.379, 0.097, (1.6583, 57.3)),  # 1
    (9.205, 0.072, None),
    (-0.741, 0.027, (1.593, 34.3)),
    (0.31, 0.04, None),
    (INF, 0.021, None),  # 5: stop
    (INF, 0.021, (1.5111, 60.6)),
    (0.348, 0.136, (1.691, 54.8)),
    (-0.549, 0.7908, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2838978A/example-1")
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
