"""US2622480A/example-1: camera lens, 6 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.88, 5.99, (1.691, 54.8)),  # 1
    (103.46, 0.57, None),
    (30.46, 11.12, (1.6645, 35.8)),
    (-94.08, 1.71, (1.7387, 28.3)),
    (25.18, 6.13, None),  # 5
    (INF, 4.28, (1.5014, 56.5)),  # 6: stop
    (33.5, 34.93, (1.691, 54.8)),
    (-57.2, 3.14, None),
    (-36.07, 6.42, (1.5163, 60.6)),
    (-114.25, 44.9724, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2622480A/example-1")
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
