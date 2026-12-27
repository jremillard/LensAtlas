"""US9759899B2/example-1: camera lens, 17 elements, 8.186 mm, f/1.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 8.186 / 1.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (63.17728, 1.6, (2.001, 25.46)),  # 1
    (43.74105, 8.6184, (1.595, 67.73)),
    (-380.43237, 0.01, None),
    (41.66604, 5.5268, (1.497, 81.61)),
    (129.28677, 0.897, None),  # 5
    (INF, 0.8, (2.001, 29.13)),
    (16.66656, 4.0189, None),
    (-60.07397, 0.81, (1.613, 44.27)),
    (19.02784, 4.0734, (2.104, 17.02)),
    (-1214.12691, 0.7448, None),  # 10
    (-59.28674, 0.7501, (2.104, 17.02)),
    (INF, 32.557, None),
    (-24.45872, 0.7598, (1.541, 47.2)),
    (40.35434, 1.5424, (2.003, 19.32)),
    (80.47481, 5.539, None),  # 15
    (-87.59959, 3.1967, (1.9, 37.37)),
    (-22.43756, 1.0, None),
    (INF, 2.5, None),  # 18: stop
    (25.0, 2.9763, (1.497, 81.61)),
    (76.74735, 0.1, None),  # 20
    (17.88882, 4.7012, (1.538, 74.7)),
    (-70.87643, 0.9721, None),
    (-26.38315, 1.0, (1.923, 18.9)),
    (101.05427, 7.5002, None),
    (-107.92915, 3.488, (2.003, 19.32)),  # 25
    (-23.25913, 0.1, None),
    (INF, 1.0, (1.752, 25.05)),
    (13.88881, 2.1426, None),
    (42.20506, 2.5002, (1.697, 55.53)),
    (-42.20571, 0.1, None),  # 30
    (18.30972, 3.0829, (1.497, 81.61)),
    (INF, 0.0, None),
    (INF, 4.0, (1.516, 64.05)),
    (INF, 10.050077, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9759899B2/example-1")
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
