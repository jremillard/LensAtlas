"""US3006249A/example-1: camera lens, 8 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (87, 6.9, (1.744, 44.9)),  # 1
    (121.4, 0.6, None),
    (33.1, 10.4, (1.744, 44.9)),
    (147.9, 3.0, (1.6668, 33.09)),
    (24.2, 5.4, None),  # 5
    (49.4, 4.4, (1.72, 50.31)),
    (60.7, 7.0, None),
    (INF, 3.0, None),  # 8: stop
    (-117.9, 4.4, (1.72, 50.31)),
    (-52.2, 3.9, None),  # 10
    (-26.2, 3.0, (1.6989, 30.05)),
    (-182.1, 10.4, (1.744, 44.9)),
    (-34.4, 6.0, None),
    (-84.3, 8.9, (1.744, 44.9)),
    (-61.9, 64.0575, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3006249A/example-1")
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
