"""US4289385A/example-1: camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.735, 10.853, (1.60311, 60.7)),  # 1: stop
    (210.9, 1.29, None),
    (33.385, 15.872, (1.51633, 64.1)),
    (77.025, 3.155, None),
    (3392.655, 3.591, (1.80518, 25.4)),  # 5
    (22.917, 9.9, None),
    (-33.391, 3.353, (1.74077, 27.8)),
    (-29.895, 2.321, None),
    (43.549, 3.234, (1.66446, 35.8)),
    (238.081, 51.2792, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4289385A/example-1")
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
