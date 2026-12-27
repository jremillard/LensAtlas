"""US10274709B2/example-4: camera lens, 14 elements, 122.217 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 122.217 / 4.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (75.91333, 4.8, (1.48749, 70.24)),  # 1
    (-901.23584, 0.15, None),
    (38.92064, 7.162, (1.497, 81.54)),
    (-275.18451, 1.31, (1.60342, 38.03)),
    (31.57478, 1.251, None),  # 5
    (44.16878, 3.935, (1.6968, 55.53)),
    (265.97731, 2.5, None),
    (-358.29452, 1.3, (1.762, 40.1)),
    (34.84547, 2.888, None),
    (-169.11451, 1.31, (1.51742, 52.43)),  # 10
    (31.52882, 3.921, (1.84666, 23.78)),
    (158.13209, 24.634, None),
    (INF, 2.0, None),  # 13: stop
    (91.21953, 6.01, (1.59522, 67.73)),
    (-37.66483, 1.3, (1.834, 37.16)),  # 15
    (-83.57932, 25.151, None),
    (-190.53218, 2.84, (1.834, 37.16)),
    (-56.7881, 1.5, None),
    (178.57868, 6.771, (1.497, 81.54)),
    (-38.36455, 1.3, (1.72342, 37.95)),  # 20
    (-274.91269, 15.49, None),
    (-67.59701, 1.3, (1.6134, 44.27)),
    (28.42693, 6.51, (1.61293, 37)),
    (213.66762, 43.775, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 1.033, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274709B2/example-4")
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
