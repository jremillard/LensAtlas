"""US9541743B2/example-12: camera lens, 13 elements, 10 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 10 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.1839, 2.134, (1.72342, 37.95)),  # 1
    (-103.2523, 1.602, None),
    (39.3346, 1.146, (1.7432, 49.34)),
    (11.4922, 1.994, None),
    (-17.9482, 0.562, (1.80518, 25.42)),  # 5
    (18.8292, 8.295, None),
    (-135.151, 1.748, (1.80518, 25.42)),
    (-22.8628, 13.972, None),
    (33.8765, 1.146, (1.63854, 55.38)),
    (-73.284, 7.509, None),  # 10
    (INF, 9.716, None),  # 11: stop
    (1050.3377, 2.191, (1.58913, 61.14)),
    (-10.9223, 0.859, (1.834, 37.16)),
    (-16.965, 0.572, None),
    (18.8345, 0.652, (1.48749, 70.23)),  # 15
    (18.9037, 0.405, (1.58144, 40.75)),
    (10.2656, 1.735, None),
    (-8.1473, 0.862, (1.804, 46.58)),
    (17.1499, 3.023, (1.497, 81.54)),
    (-13.3324, 0.0, None),  # 20
    (46.1892, 2.546, (1.497, 81.54)),
    (-10.8541, 0.344, None),
    (16.467, 2.906, (1.497, 81.54)),
    (-1073.5805, 5.17, None),
    (INF, 20.047, (1.51633, 64.14)),  # 25
    (INF, 0.859, (1.50847, 61.19)),
    (INF, 0.002286, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541743B2/example-12")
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
