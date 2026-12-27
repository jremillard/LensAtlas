"""US9389400B2/example-11: camera lens, 24 elements, 51.511 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23
EPD = 51.511 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (180.37474, 2.39, (1.801, 34.97)),  # 1
    (69.14868, 7.85, (1.497, 81.54)),
    (-481.66507, 0.2, None),
    (60.15068, 7.5, (1.43875, 94.94)),
    (1142.76498, 0.2, None),  # 5
    (76.86117, 4.5, (1.497, 81.54)),
    (187.53228, 1.697, None),
    (111.60159, 5.71, (1.72047, 34.71)),
    (-39.89381, 1.55, (1.6223, 53.17)),
    (24.07077, 4.98, None),  # 10
    (-64.7523, 1.26, (1.497, 81.54)),
    (24.25512, 5.408, (1.84661, 23.88)),
    (94.37171, 2.799, None),
    (-28.39083, 1.25, (1.91082, 35.25)),
    (193.35819, 10.593, None),  # 15
    (-2763.02905, 2.95, (1.801, 34.97)),
    (-42.42344, 0.1, None),
    (118.96564, 4.31, (1.59282, 68.62)),
    (-37.94715, 1.15, (1.84666, 23.78)),
    (-229.69252, 7.412, None),  # 20
    (389.16162, 2.2, (1.68893, 31.07)),
    (-215.34129, 21.36, None),
    (INF, 1.3, None),  # 23: stop
    (27.53581, 7.001, (1.497, 81.54)),
    (-57.95147, 0.15, None),  # 25
    (36.50795, 2.55, (1.65412, 39.68)),
    (105.69164, 1.61, None),
    (-54.28866, 1.21, (1.90366, 31.31)),
    (22.84035, 6.968, (1.497, 81.54)),
    (-80.66013, 2.5, None),  # 30
    (381.31349, 3.771, (1.80518, 25.42)),
    (-25.25989, 0.95, (1.58913, 61.13)),
    (39.74943, 3.501, None),
    (-39.07424, 1.05, (1.801, 34.97)),
    (67.59646, 4.073, None),  # 35
    (53.40416, 5.837, (1.8, 29.84)),
    (-38.04851, 4.001, None),
    (47.49724, 6.893, (1.48749, 70.24)),
    (-27.13146, 1.31, (1.80518, 25.42)),
    (-85.37597, 3.001, None),  # 40
    (-29.19153, 1.31, (1.91082, 35.25)),
    (-47.66122, 25.665, None),
    (INF, 2.85, (1.51633, 64.14)),
    (INF, 1.998829, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9389400B2/example-11")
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
