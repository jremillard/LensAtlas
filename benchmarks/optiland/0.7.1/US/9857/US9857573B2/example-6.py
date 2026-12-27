"""US9857573B2/example-6: telephoto lens, 21 elements, 102.923 mm, f/4.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22
EPD = 102.923 / 4.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (245.8095, 2.22, (1.83481, 42.72)),  # 1
    (107.21876, 8.092, (1.497, 81.54)),
    (-1141.17154, 0.1, None),
    (100.21881, 7.654, (1.43875, 94.94)),
    (33201.75554, 49.385, None),  # 5
    (-1239.5927, 3.888, (1.6516, 58.55)),
    (-41.76492, 1.0, (1.72916, 54.68)),
    (-115.23571, 2.425, None),
    (-199.35565, 1.01, (1.72916, 54.68)),
    (23.60406, 3.677, (1.80518, 25.42)),  # 10
    (54.68729, 2.6, None),
    (-69.50409, 1.0, (1.788, 47.37)),
    (258.80679, 29.808, None),
    (85.79751, 4.693, (1.6968, 55.53)),
    (-51.09839, 0.1, None),  # 15
    (38.11402, 6.458, (1.497, 81.54)),
    (-36.18138, 1.0, (1.90043, 37.37)),
    (103.37686, 2.0, None),
    (29.99892, 6.51, (1.65412, 39.68)),
    (-31.15673, 1.0, (1.57501, 41.5)),  # 20
    (21.50234, 3.015, None),
    (INF, 9.485, None),  # 22: stop
    (50.39261, 3.623, (1.59522, 67.73)),
    (-62.84452, 0.576, None),
    (-39.96783, 1.0, (1.834, 37.16)),  # 25
    (415.9456, 0.1, None),
    (41.91854, 1.01, (1.6779, 55.34)),
    (20.1158, 4.53, (1.51742, 52.43)),
    (-37.2251, 7.405, None),
    (175.42627, 1.0, (1.618, 63.33)),  # 30
    (18.81896, 1.473, None),
    (75.02252, 1.01, (1.497, 81.54)),
    (13.84323, 3.383, (1.61772, 49.81)),
    (34.75715, 5.476, None),
    (-250.01927, 3.0, (1.58144, 40.75)),  # 35
    (-50.02712, 35.816, None),
    (INF, 2.15, (1.54763, 54.99)),
    (INF, 0.7, (1.49784, 54.95)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9857573B2/example-6")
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
