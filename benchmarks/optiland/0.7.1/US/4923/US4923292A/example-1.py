"""US4923292A/example-1: camera lens, 8 elements, 49.97 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 49.97 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.495, 1.65, (1.51633, 64.1)),  # 1
    (24.144, 14.08, None),
    (22.308, 4.16, (1.58313, 59.4)),
    (2539.384, 0.1, None),
    (14.753, 3.06, (1.69895, 30.1)),  # 5
    (12.304, 8.462272, None),
    (INF, 6.087728, None),  # 7: stop
    (-15.364, 1.3, (1.80518, 25.4)),
    (308.065, 0.52, None),
    (-121.136, 4.28, (1.72, 46)),  # 10
    (-19.091, 0.46, None),
    (57.74, 3.42, (1.8061, 40.9)),
    (-69.466, 1.0, None),
    (121.956, 1.3, (1.7495, 35.3)),
    (40.95, 5.69, None),  # 15
    (220.799, 2.64, (1.74077, 27.8)),
    (-121.188, 37.9016, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4923292A/example-1")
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
