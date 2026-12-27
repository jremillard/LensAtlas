"""US10274698B2/example-1: camera lens, 22 elements, 51.501 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26
EPD = 51.501 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (227.53208, 2.0, (1.48749, 70.24)),  # 1
    (58.06068, 1.1, None),
    (54.24869, 4.999, (1.84667, 23.79)),
    (89.11491, 8.536, None),
    (-183.2674, 2.0, (1.8515, 40.78)),  # 5
    (145.81689, 2.172, None),
    (167.9109, 6.768, (1.497, 81.54)),
    (-99.07974, 10.172, None),
    (73.95686, 2.2, (1.84667, 23.79)),
    (46.20207, 9.433, (1.43875, 94.66)),  # 10
    (INF, 0.2, None),
    (63.89396, 6.087, (1.72916, 54.68)),
    (399.48871, 14.039, None),
    (-334.18732, 1.201, (1.90043, 37.37)),
    (37.98668, 4.44, None),  # 15
    (-34.45616, 1.2, (1.497, 81.54)),
    (59.68418, 0.7, None),
    (59.05649, 4.82, (1.84667, 23.79)),
    (-59.05649, 1.2, (1.8515, 40.78)),
    (259.91618, 22.245, None),  # 20
    (383.97122, 2.538, (1.90366, 31.31)),
    (-102.36294, 0.2, None),
    (214.98722, 4.862, (1.603, 65.44)),
    (-36.73949, 1.2, (1.71736, 29.51)),
    (-198.1162, 13.006, None),  # 25
    (INF, 2.172, None),  # 26: stop
    (42.08259, 5.227, (1.56883, 56.04)),
    (-421.05708, 0.393, None),
    (46.57231, 7.179, (1.43875, 94.66)),
    (-34.00142, 1.201, (1.85025, 30.05)),  # 30
    (59.79695, 7.569, None),
    (146.12182, 4.807, (1.84667, 23.79)),
    (-42.10362, 0.4, None),
    (39.90271, 4.318, (1.603, 65.44)),
    (-240.42306, 1.2, (1.95375, 32.32)),  # 35
    (26.81888, 6.525, None),
    (36.79585, 3.0, (1.90366, 31.31)),
    (67.98562, 4.525, None),
    (-24.57063, 1.2, (1.51633, 64.14)),
    (-39.43088, 5.0, None),  # 40
    (INF, 2.0, (1.51633, 64.14)),
    (INF, 30.658, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274698B2/example-1")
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
