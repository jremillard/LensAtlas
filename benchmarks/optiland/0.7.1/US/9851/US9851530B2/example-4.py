"""US9851530B2/example-4: camera lens, 12 elements, 35.077 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 35.077 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (400.53646, 2.675, (1.72916, 54.68)),  # 1
    (-102.34406, 0.1, None),
    (24.5319, 1.8, (1.80518, 25.42)),
    (16.79657, 2.813, None),
    (17.97072, 4.933, (1.89286, 20.36)),  # 5
    (20.80446, 4.668, None),
    (INF, 2.885, None),  # 7: stop
    (-43.14742, 1.0, (1.84666, 23.78)),
    (47.19294, 4.026, None),
    (-12.91769, 1.786, (1.84666, 23.78)),  # 10
    (219.83066, 5.518, (1.755, 52.32)),
    (-19.14539, 0.1, None),
    (-892.12301, 3.985, (2.00272, 19.32)),
    (-33.95609, 12.883, None),
    (31.38914, 6.637, (1.497, 81.61)),  # 15
    (-45.24738, 1.32, (1.9165, 31.6)),
    (-117.53862, 16.58, None),
    (34.91355, 2.455, (1.9165, 31.6)),
    (16.88075, 6.273, (1.497, 81.54)),
    (307.01101, 2.0, None),  # 20
    (42.37804, 3.0, (1.51633, 64.14)),
    (150.8905, 2.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 15.335, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9851530B2/example-4")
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
