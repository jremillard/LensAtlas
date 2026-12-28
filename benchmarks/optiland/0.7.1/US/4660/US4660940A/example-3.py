"""US4660940A/example-3: camera lens, 8 elements, 100 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 100 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (2661.09, 8.142, (1.51633, 64.1)),  # 1
    (-581.075, 0.354, None),
    (138.923, 4.425, (1.67003, 47.3)),
    (44.532, 22.213, None),
    (-132.516, 3.54, (1.62004, 36.3)),  # 5
    (74.338, 12.761, None),
    (983.662, 9.452, (1.71736, 29.5)),
    (-143.762, 0.531, None),
    (71.417, 21.062, (1.65844, 50.9)),
    (-181.489, 37.54, None),  # 10
    (INF, 0.0, None),  # 11: stop
    (143.829, 9.982, (1.6968, 55.5)),
    (-34.956, 5.381, (1.834, 37.2)),
    (89.384, 4.425, None),
    (INF, 5.823, (1.6968, 55.5)),  # 15
    (-65.134, 136.3738, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4660940A/example-3")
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
