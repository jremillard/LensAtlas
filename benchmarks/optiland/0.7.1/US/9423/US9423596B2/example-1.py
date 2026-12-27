"""US9423596B2/example-1: camera lens, 19 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.9363, 0.28, (1.7725, 49.6)),  # 1
    (12.319, 0.01, None),
    (2.9576, 0.11, (1.618, 63.33)),
    (0.9988, 0.45, None),
    (4.8007, 0.13, (1.80518, 25.42)),  # 5
    (1.1389, 0.43, None),
    (3.9048, 0.07, (1.48749, 70.23)),
    (2.116, 0.53, None),
    (7.6245, 0.53, (1.90366, 31.32)),
    (-0.9548, 0.0, (1.56002, 37.65)),  # 10
    (-0.9548, 0.1, (1.84661, 23.78)),
    (-3.5546, 0.29, None),
    (-2.0163, 0.05, (1.60562, 43.7)),
    (7.6677, 0.0, (1.56002, 37.65)),
    (7.6677, 0.21, (1.80518, 25.42)),  # 15
    (-2.1903, 0.38, None),
    (INF, 0.3, None),  # 17: stop
    (1.1391, 0.14, (1.51633, 64.14)),
    (1.5798, 0.13, None),
    (2.5125, 0.1, (1.51823, 58.9)),  # 20
    (1.4009, 0.32, None),
    (2.3878, 0.08, (1.80518, 25.42)),
    (1.1106, 0.0, (1.56002, 37.65)),
    (1.1106, 0.24, (1.497, 81.54)),
    (-3.9634, 0.01, None),  # 25
    (5.2415, 0.25, (1.497, 81.54)),
    (-1.1023, 0.0, (1.56002, 37.65)),
    (-1.1023, 0.14, (1.80518, 25.42)),
    (-3.8992, 0.15, None),
    (47.7185, 0.23, (1.8, 29.84)),  # 30
    (-3.0888, 1.21, None),
    (INF, 0.11, (1.51633, 64.14)),
    (INF, 0.29, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9423596B2/example-1")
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
