"""US3506336A/table-1: camera lens, 8 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (450, 7.0, (1.58913, 61.2)),  # 1
    (80.137, 47.0, None),
    (-2300, 10.0, (1.762, 40.3)),
    (-292.234, 2.0, None),
    (95.7, 18.0, (1.77252, 49.6)),  # 5
    (-707.468, 1.0, None),
    (80, 8.0, (1.53172, 48.9)),
    (84.488, 11.43, None),
    (INF, 6.57, None),  # 9: stop
    (-91.5, 6.5, (1.74077, 27.7)),  # 10
    (98.025, 8.0, None),
    (1000, 4.0, (1.834, 37.2)),
    (71, 19.0, (1.77252, 49.6)),
    (-89.354, 0.5, None),
    (-600, 10.0, (1.77252, 49.6)),  # 15
    (-110.648, 103.9618, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3506336A/table-1")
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
