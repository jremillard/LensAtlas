"""US5627685A/example-1: camera lens, 11 elements, 295.4 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19  # the stop is 3.1279 behind it, no result depends on that
EPD = 295.4 / 2.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (314.096, 5.6467, (1.51633, 64.15)),  # 1
    (1048.7373, 0.15, None),
    (118.867, 14.0951, (1.43875, 94.97)),
    (-6593.8754, 0.15, None),
    (77.5748, 12.9173, (1.497, 81.61)),  # 5
    (235.7509, 1.9026, None),
    (241.6482, 4.45, (1.834, 37.16)),
    (73.2837, 42.2, None),
    (97.8095, 10.7405, (1.834, 37.16)),
    (-2064.267, 4.2924, None),  # 10
    (-215.9559, 6.9192, (1.80518, 25.43)),
    (-88.4628, 5.5, (1.6727, 32.1)),
    (125.6399, 5.1473, None),
    (254.9981, 3.3036, (1.6134, 43.84)),
    (41.7484, 8.7235, (1.80518, 25.43)),  # 15
    (58.2961, 40.8978, None),
    (535.6268, 2.24, (1.58144, 40.75)),
    (79.1612, 6.0962, (1.48749, 70.2)),
    (-115.5703, 113.1481, None),  # 19: stop
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5627685A/example-1")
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
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
