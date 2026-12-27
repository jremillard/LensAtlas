"""US10168513B2/example-3: camera lens, 20 elements, 18.773 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29
EPD = 18.773 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.69514, 2.299, (2.001, 29.13)),  # 1
    (33.73916, 13.59, None),
    (-141.10134, 2.2, (1.89992, 37.47)),
    (110.49207, 4.49, None),
    (62.57255, 3.835, (1.75211, 25.05)),  # 5
    (91.17471, 14.892, None),
    (-322.87061, 3.659, (1.59282, 68.62)),
    (-107.64311, 7.588, None),
    (122.22826, 2.199, (1.77699, 28.92)),
    (57.09231, 13.32, (1.51194, 79.04)),  # 10
    (-66.87108, 0.12, None),
    (61.62506, 3.588, (1.883, 40.76)),
    (121.2014, 1.188, None),
    (52.54675, 3.912, (1.59051, 68.94)),
    (384.98538, 0.771, None),  # 15
    (90.86711, 1.199, (1.9, 31.91)),
    (22.1534, 6.471, None),
    (-42.84531, 1.199, (1.59282, 68.62)),
    (60.83884, 0.12, None),
    (41.21202, 4.012, (1.9, 26.5)),  # 20
    (-64.98293, 0.617, None),
    (-34.902, 2.0, (1.72776, 51.66)),
    (-830.66341, 36.574, None),
    (88.95522, 1.051, (1.9, 38)),
    (28.17694, 6.05, (1.43875, 94.66)),  # 25
    (-183.82577, 0.15, None),
    (43.19999, 3.088, (1.9, 32.61)),
    (158.51445, 16.192, None),
    (INF, 2.0, None),  # 29: stop
    (53.80944, 2.757, (1.9, 38)),  # 30
    (397.21405, 10.352, None),
    (78.35478, 1.1, (1.79467, 28.91)),
    (23.10345, 7.029, (1.497, 81.54)),
    (-50.73233, 7.219, None),
    (47.19526, 10.01, (1.497, 81.54)),  # 35
    (-20.79019, 3.0, (1.99799, 29.34)),
    (104.36447, 0.0, None),
    (INF, 2.3, (1.51633, 64.14)),
    (INF, 22.012, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10168513B2/example-3")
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
