"""US4447137A/example-1: telephoto lens, 7 elements, 135 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 135 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.573, 11.45, (1.618, 63.4)),  # 1
    (3710.762, 0.1, None),
    (50.679, 4.05, (1.7495, 35.3)),
    (38.886, 10.07, (1.72916, 54.7)),
    (94.734, 3.68, None),  # 5
    (383.622, 10.16, (1.68893, 31.1)),
    (29.564, 22.43537, None),
    (INF, 4.29463, None),  # 8: stop
    (-41.519, 3.55, (1.80518, 25.4)),
    (-41.5, 16.7, None),  # 10
    (70.634, 4.05, (1.7, 48.1)),
    (119.936, 4.05, None),
    (250.369, 3.54, (1.7, 48.1)),
    (1996.195, 40.9839, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4447137A/example-1")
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
