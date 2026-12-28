"""US4392724A/embodiment-1: telephoto lens, 10 elements, 105 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 105 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (74.5, 5.0, (1.77279, 49.4)),  # 1
    (-1042.7, 0.15, None),
    (29, 5.0, (1.717, 48.1)),
    (57, 2.0, None),
    (91.28, 2.0, (1.7495, 35.2)),  # 5
    (24.131, 13.9866, None),
    (-31.19, 2.0, (1.68893, 31.1)),
    (300, 10.5, (1.7335, 51.1)),
    (-41.983, 1.5, None),
    (INF, 1.5, None),  # 10: stop
    (310.3, 5.0, (1.6935, 53.8)),
    (-70.248, 8.1258, None),
    (-191.637, 4.0, (1.59507, 35.5)),
    (-55.637, 2.0, None),
    (-114.216, 1.8, (1.79668, 45.5)),  # 15
    (50.88, 1.8, None),
    (45.69, 6.0, (1.59507, 35.5)),
    (-175.85, 4.6, None),
    (-38.545, 2.0, (1.80454, 39.6)),
    (-77.213, 43.1068, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4392724A/embodiment-1")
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
