"""US2019985A/example-1: camera lens, 7 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.9, 0.15, (1.6135, 59.4)),  # 1
    (6.1, 0.005, None),
    (0.44, 0.175, (1.6135, 59.4)),
    (-1.65, 0.02, (1.579, 40.4)),
    (0.307, 0.105, None),  # 5
    (INF, 0.09, None),  # 6: stop
    (-0.35, 0.02, (1.579, 40.4)),
    (3.8, 0.21, (1.6437, 48.3)),
    (-0.523, 0.005, None),
    (INF, 0.08, (1.6135, 59.4)),  # 10
    (-1.12, 0.005, None),
    (1.74, 0.06, (1.6135, 59.4)),
    (INF, 0.6073, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2019985A/example-1")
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
