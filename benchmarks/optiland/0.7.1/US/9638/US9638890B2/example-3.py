"""US9638890B2/example-3: wide-angle lens, 11 elements, 4.089 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 4.089 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.43143, 3.034, (1.51633, 64.14)),  # 1
    (49.66266, 0.1, None),
    (16.43232, 1.039, (1.71299, 53.87)),
    (6.63415, 2.683, None),
    (17.56424, 0.8, (1.71299, 53.87)),  # 5
    (6.12874, 3.103, None),
    (-13.47581, 4.51, (1.48749, 70.24)),
    (-22.84891, 0.1, None),
    (19.48408, 1.086, (1.8, 35.83)),
    (9.99724, 0.791, None),  # 10
    (20.70216, 4.282, (1.90366, 31.31)),
    (-28.6923, 4.777, None),
    (INF, 2.252, None),  # 13: stop
    (-21.368, 2.317, (1.71299, 53.87)),
    (-10.60228, 0.1, None),  # 15
    (36.49841, 2.626, (1.618, 63.33)),
    (-8.5002, 1.104, (1.88318, 24.65)),
    (-24.86007, 0.1, None),
    (10.25621, 1.675, (1.89959, 38.04)),
    (7.05702, 2.853, (1.497, 81.54)),  # 20
    (-50.72202, 5.0, None),
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 2.695, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638890B2/example-3")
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
