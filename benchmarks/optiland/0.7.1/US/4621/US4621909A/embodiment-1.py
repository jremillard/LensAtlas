"""US4621909A/embodiment-1: camera lens, 7 elements, 51.6 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51.6 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.885, 4.8, (1.79668, 45.5)),  # 1
    (323.526, 0.1, None),
    (27.794, 5.0, (1.79631, 41)),
    (41.731, 1.7, None),
    (86.627, 1.6, (1.69895, 30.1)),  # 5
    (18.136, 8.0, None),
    (INF, 7.195, None),  # 7: stop
    (-17.038, 1.0, (1.72825, 28.3)),
    (-400, 7.0, (1.79668, 45.5)),
    (-27.275, 0.2, None),  # 10
    (-105.064, 4.4, (1.713, 54)),
    (-31.505, 0.916, None),
    (125, 2.8, (1.77279, 49.4)),
    (-210.375, 38.1187, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4621909A/embodiment-1")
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
