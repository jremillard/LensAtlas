"""US10274698B2/example-7: camera lens, 21 elements, 51.843 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24
EPD = 51.843 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-437.49696, 2.2, (1.48749, 70.24)),  # 1
    (53.00212, 2.314, None),
    (56.12068, 4.498, (1.80518, 25.42)),
    (101.4395, 5.525, None),
    (-251.79787, 2.2, (1.91082, 35.25)),  # 5
    (293.38827, 0.854, None),
    (194.0446, 7.723, (1.497, 81.54)),
    (-94.83711, 9.271, None),
    (89.44581, 2.3, (1.78529, 25.74)),
    (47.99611, 9.861, (1.497, 81.54)),  # 10
    (20662.40443, 0.12, None),
    (66.14819, 5.346, (1.66042, 58.48)),
    (203.30357, 1.365, None),
    (42.99352, 6.864, (1.48749, 70.24)),
    (-615.74631, 0.999, None),  # 15
    (137.57499, 2.093, (1.72916, 54.68)),
    (29.74855, 6.239, None),
    (-66.24496, 1.001, (1.62617, 60.57)),
    (35.11754, 0.941, None),
    (37.88097, 5.017, (1.81932, 24.93)),  # 20
    (-213.41456, 3.333, None),
    (-52.51048, 0.999, (1.89254, 38.75)),
    (590.54449, 40.54, None),
    (INF, 1.549, None),  # 24: stop
    (125.92581, 2.702, (1.84667, 23.83)),  # 25
    (-172.92957, 0.199, None),
    (31.11702, 9.25, (1.53775, 74.7)),
    (-30.34845, 1.099, (1.91125, 28.68)),
    (156.0421, 6.793, None),
    (1708.93466, 3.981, (1.84667, 23.79)),  # 30
    (-41.03903, 1.002, None),
    (34.02331, 4.868, (1.99905, 19.61)),
    (16.83638, 4.846, (1.78952, 42.52)),
    (74.60924, 1.715, None),
    (-400.167, 4.67, (1.43875, 94.66)),  # 35
    (-25.45485, 1.0, (1.95375, 32.32)),
    (28.35071, 12.799, None),
    (45.11234, 3.987, (1.8765, 21.26)),
    (-750.24384, 0.0, None),
    (INF, 2.3, (1.51633, 64.14)),  # 40
    (INF, 26.174, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274698B2/example-7")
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
