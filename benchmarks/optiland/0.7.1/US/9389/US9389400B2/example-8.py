"""US9389400B2/example-8: camera lens, 23 elements, 51.514 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21
EPD = 51.514 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (303.4785, 2.39, (1.801, 34.97)),  # 1
    (75.71759, 7.85, (1.497, 81.54)),
    (-338.62836, 0.2, None),
    (67.27723, 6.6, (1.43875, 94.94)),
    (706.55071, 0.2, None),  # 5
    (67.16666, 4.95, (1.497, 81.54)),
    (287.4615, 1.199, None),
    (98.1837, 5.71, (1.72047, 34.71)),
    (-49.05401, 1.55, (1.6223, 53.17)),
    (24.62771, 6.235, None),  # 10
    (-75.51985, 1.26, (1.497, 81.54)),
    (25.58057, 5.388, (1.84661, 23.88)),
    (106.72525, 3.704, None),
    (-31.24101, 1.25, (1.91082, 35.25)),
    (268.03486, 14.153, None),  # 15
    (-521.95122, 2.95, (1.801, 34.97)),
    (-44.70833, 0.1, None),
    (73.37158, 4.31, (1.618, 63.33)),
    (-43.22381, 1.15, (1.80518, 25.42)),
    (INF, 26.71, None),  # 20
    (INF, 1.3, None),  # 21: stop
    (27.81729, 6.868, (1.497, 81.54)),
    (-57.84476, 0.15, None),
    (34.09999, 2.55, (1.65412, 39.68)),
    (102.68991, 1.61, None),  # 25
    (-54.83237, 1.21, (1.90366, 31.31)),
    (23.14151, 5.662, (1.497, 81.54)),
    (-87.93105, 2.5, None),
    (372.91281, 3.771, (1.80518, 25.42)),
    (-24.31863, 0.95, (1.58913, 61.13)),  # 30
    (36.29877, 3.256, None),
    (-44.08151, 1.05, (1.801, 34.97)),
    (60.80519, 3.831, None),
    (50.53032, 5.748, (1.8, 29.84)),
    (-39.43779, 4.0, None),  # 35
    (48.86127, 8.012, (1.48749, 70.24)),
    (-26.40743, 1.31, (1.80518, 25.42)),
    (-86.68447, 3.157, None),
    (-27.7077, 1.31, (1.91082, 35.25)),
    (-44.10429, 24.901, None),  # 40
    (INF, 2.85, (1.51633, 64.14)),
    (INF, 2.000197, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9389400B2/example-8")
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
