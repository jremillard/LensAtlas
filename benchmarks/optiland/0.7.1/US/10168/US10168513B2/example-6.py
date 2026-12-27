"""US10168513B2/example-6: camera lens, 21 elements, 18.656 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29
EPD = 18.656 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.66549, 2.299, (1.91082, 35.25)),  # 1
    (34.00689, 14.131, None),
    (-124.89531, 2.2, (1.9048, 36.44)),
    (111.74292, 6.718, None),
    (67.81472, 3.648, (1.85475, 21.63)),  # 5
    (106.68591, 9.474, None),
    (-145.76618, 5.398, (1.59282, 68.62)),
    (-83.81236, 7.367, None),
    (102.39892, 2.2, (1.82445, 25.85)),
    (50.91658, 13.321, (1.53775, 74.7)),  # 10
    (-71.89671, 0.12, None),
    (67.67433, 3.402, (1.883, 40.76)),
    (138.90793, 0.948, None),
    (48.33546, 4.174, (1.59282, 68.62)),
    (239.11911, 0.512, None),  # 15
    (68.13696, 1.2, (1.9, 28.7)),
    (21.87709, 5.82, None),
    (-51.44792, 1.199, (1.59282, 68.62)),
    (49.56987, 0.429, None),
    (36.0722, 4.158, (1.85209, 23.99)),  # 20
    (-71.76114, 1.688, None),
    (-37.24351, 2.0, (1.81198, 47.92)),
    (247.39993, 30.9, None),
    (77.47632, 1.051, (1.9, 38)),
    (27.83184, 5.927, (1.43875, 94.66)),  # 25
    (-150.3756, 0.15, None),
    (40.7163, 3.04, (1.9, 31.31)),
    (132.44096, 16.48, None),
    (INF, 10.0, None),  # 29: stop
    (63.96933, 2.952, (1.9, 38)),  # 30
    (-549.55272, 7.105, None),
    (77.19422, 1.682, (1.74089, 27.96)),
    (21.83532, 7.118, (1.53775, 74.7)),
    (-58.27739, 0.12, None),
    (42.96027, 10.009, (1.47376, 87.6)),  # 35
    (-25.04039, 1.2, (1.95375, 32.32)),
    (43.3657, 2.014, None),
    (220.98577, 2.0, (1.9, 22.58)),
    (-311.28328, 0.0, None),
    (INF, 2.3, (1.51633, 64.14)),  # 40
    (INF, 27.093, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10168513B2/example-6")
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
