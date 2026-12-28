"""US7173776B2/embodiment-1: fisheye lens, 10 elements, 2.96 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 2.96 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.707, 1.8, (1.51633, 64.1)),  # 1
    (15.733, 3.97, None),
    (24.769, 1.2, (1.7725, 49.6)),
    (10.615, 3.26, None),
    (16.814, 1.0, (1.7725, 49.6)),  # 5
    (7.735, 4.18, None),
    (121.674, 6.73, (1.69895, 30.1)),
    (-8.589, 1.18, (1.72916, 54.7)),
    (10.821, 0.87, None),
    (25.355, 7.13, (1.7552, 27.5)),  # 10
    (-25.355, 3.328, None),
    (INF, 4.842, None),  # 12: stop
    (310.905, 1.04, (1.84666, 23.8)),
    (10.209, 3.84, (1.72916, 54.7)),
    (-21.803, 0.1, None),  # 15
    (25.683, 3.61, (1.48749, 70.2)),
    (-25.683, 1.49, None),
    (13.401, 3.48, (1.48749, 70.2)),
    (15471.231, 8.86, None),
    (INF, 1.75, (1.51633, 64.1)),  # 20
    (INF, -0.0025, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7173776B2/embodiment-1")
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
