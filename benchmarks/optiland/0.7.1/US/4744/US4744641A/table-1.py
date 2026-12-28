"""US4744641A/table-1: projection lens, 4 elements, 525.09 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 525.09 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (543.9, 6.0, (1.6204, 60.33)),  # 1
    (94.11, 24.21, None),
    (230.1, 12.0, (1.6477, 33.85)),
    (-3264.78, 59.27, None),
    (INF, 50.0, None),  # 5: stop
    (-144.09, 3.65, (1.7174, 29.51)),
    (-578.4, 0.0, None),
    (838.2, 12.7, (1.5168, 64.17)),
    (-91, 754.1474, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4744641A/table-1")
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
