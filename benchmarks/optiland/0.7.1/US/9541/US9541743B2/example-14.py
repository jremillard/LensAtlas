"""US9541743B2/example-14: camera lens, 14 elements, 10 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 10 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.4582, 2.729, (1.7725, 49.6)),  # 1
    (-147.9167, 0.317, None),
    (36.5717, 1.588, (1.72916, 54.68)),
    (14.3687, 3.792, None),
    (-25.2759, 0.767, (1.80518, 25.42)),  # 5
    (26.296, 4.634, None),
    (-19.9011, 1.109, (1.618, 63.33)),
    (-28540.6466, 2.552, (1.69895, 30.13)),
    (-19.2799, 15.743, None),
    (36.0796, 2.513, (1.72047, 34.71)),  # 10
    (-37.6616, 0.4, None),
    (-35.4435, 0.71, (1.85026, 32.27)),
    (-99.8243, 26.866, None),
    (27.0951, 1.701, (1.497, 81.54)),
    (-65.9862, 0.794, None),  # 15
    (INF, 1.985, None),  # 16: stop
    (-20.8458, 1.191, (1.51742, 52.43)),
    (16.2859, 0.617, None),
    (125.004, 2.863, (1.48749, 70.24)),
    (-8.0234, 0.177, None),  # 20
    (-7.7914, 1.195, (1.788, 47.37)),
    (32.4539, 3.924, (1.497, 81.54)),
    (-16.9401, 0.39, None),
    (119.5908, 4.249, (1.53715, 74.81)),
    (-14.1508, 0.475, None),  # 25
    (29.6587, 2.084, (1.43875, 94.94)),
    (-77.4035, 7.156, None),
    (INF, 27.792, (1.51633, 64.14)),
    (INF, 1.191, (1.50847, 61.19)),
    (INF, 0.001999, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541743B2/example-14")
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
