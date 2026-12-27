"""US9638891B2/example-10: camera lens, 8 elements, 15.88 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 15.88 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.55868, 2.858, (1.51633, 64.14)),  # 1
    (-82.82219, 0.155, None),
    (10.81899, 3.634, (1.48749, 70.24)),
    (5.8572, 5.16, None),
    (-7.29362, 0.804, (1.52249, 59.83)),  # 5
    (16.99499, 0.791, None),
    (INF, 3.075, (1.71299, 53.87)),
    (-11.29784, 1.5, None),
    (INF, 1.822, None),  # 9: stop
    (-240.00265, 3.396, (1.62041, 60.29)),  # 10
    (-8.1992, 3.088, (1.84666, 23.78)),
    (-11.62639, 0.1, None),
    (18.03886, 0.81, (1.64769, 33.79)),
    (8.75382, 3.242, (1.497, 81.54)),
    (-239.97701, 14.835, None),  # 15
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 0.895, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638891B2/example-10")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
