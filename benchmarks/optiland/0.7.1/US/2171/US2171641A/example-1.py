"""US2171641A/example-1: camera lens, 7 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.578, 0.108, (1.564, 61)),  # 1
    (5.24, 0.003, None),
    (0.31, 0.108, (1.62, 60)),
    (0.693, 0.042, (1.673, 32)),
    (0.218, 0.113, None),  # 5
    (INF, 0.08, None),  # 6: stop
    (-0.33, 0.069, (1.592, 58)),
    (-0.227, 0.031, (1.533, 49)),
    (5.71, 0.008, None),
    (-12.3, 0.058, (1.62, 60)),  # 10
    (-0.539, 0.003, None),
    (1.101, 0.081, (1.62, 60)),
    (-1.348, 0.525, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2171641A/example-1")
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
