"""US10274698B2/example-10: camera lens, 20 elements, 51.717 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24
EPD = 51.717 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (84.33302, 2.3, (1.497, 81.54)),  # 1
    (46.47702, 1.245, None),
    (45.5022, 2.939, (1.92286, 20.88)),
    (56.56331, 9.512, None),
    (-169.7109, 2.3, (1.90265, 35.72)),  # 5
    (267.6183, 1.09, None),
    (176.97175, 7.055, (1.43875, 94.66)),
    (-108.07583, 12.813, None),
    (81.86593, 2.2, (1.80518, 25.42)),
    (46.46573, 10.018, (1.43875, 94.66)),  # 10
    (-495.059, 0.119, None),
    (54.03392, 5.821, (1.74808, 52.94)),
    (182.13623, 8.565, None),
    (219.25407, 2.67, (1.43875, 94.66)),
    (-269.90546, 1.0, None),  # 15
    (86.81531, 1.2, (1.59536, 65.33)),
    (22.16664, 5.913, None),
    (-58.24121, 1.2, (1.74431, 53.57)),
    (63.12221, 0.708, None),
    (44.76345, 3.702, (1.80518, 25.42)),  # 20
    (-245.08708, 8.92, None),
    (-27.41677, 1.2, (1.497, 81.54)),
    (-228.52236, 24.682, None),
    (INF, 1.549, None),  # 24: stop
    (113.98776, 3.527, (1.71855, 55.3)),  # 25
    (-92.98804, 0.199, None),
    (36.95164, 7.753, (1.497, 81.54)),
    (-36.99799, 1.3, (1.93407, 24.09)),
    (500.91063, 7.477, None),
    (59.75851, 4.61, (1.84667, 23.79)),  # 30
    (-79.40423, 0.12, None),
    (27.4918, 6.385, (1.59282, 68.62)),
    (-90.28915, 1.4, (1.90627, 37.37)),
    (21.75573, 11.494, None),
    (85.84535, 3.702, (1.54993, 45.64)),  # 35
    (-50.12489, 3.179, None),
    (-25.65613, 1.2, (1.82646, 45.35)),
    (-61.80456, 5.0, None),
    (INF, 2.0, (1.51633, 64.14)),
    (INF, 26.455, None),  # 40
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274698B2/example-10")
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
