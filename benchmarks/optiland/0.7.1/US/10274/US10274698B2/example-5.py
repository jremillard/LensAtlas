"""US10274698B2/example-5: camera lens, 20 elements, 51.754 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24
EPD = 51.754 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (101.58186, 2.3, (1.48749, 70.24)),  # 1
    (46.93448, 1.345, None),
    (46.6581, 3.841, (1.80809, 22.76)),
    (63.76593, 8.588, None),
    (-178.82703, 2.3, (1.91082, 35.25)),  # 5
    (262.87038, 1.206, None),
    (194.77054, 7.181, (1.43875, 94.66)),
    (-101.68079, 12.585, None),
    (78.64071, 2.2, (1.80518, 25.42)),
    (46.58638, 10.307, (1.43875, 94.66)),  # 10
    (-463.38032, 0.119, None),
    (52.71886, 5.964, (1.74808, 52.94)),
    (152.88037, 8.251, None),
    (290.54416, 2.665, (1.43875, 94.66)),
    (-262.55976, 1.001, None),  # 15
    (84.83984, 1.2, (1.59522, 67.73)),
    (22.01212, 5.838, None),
    (-60.55231, 1.2, (1.741, 52.64)),
    (62.66885, 0.59, None),
    (43.70235, 3.744, (1.80518, 25.42)),  # 20
    (-293.40033, 8.894, None),
    (-27.18456, 1.2, (1.497, 81.54)),
    (-211.67295, 24.676, None),
    (INF, 1.55, None),  # 24: stop
    (112.95222, 3.599, (1.71855, 55.3)),  # 25
    (-95.58218, 0.199, None),
    (37.10173, 7.907, (1.497, 81.54)),
    (-36.93928, 1.3, (1.93407, 24.09)),
    (520.96761, 7.003, None),
    (60.11914, 4.675, (1.84667, 23.79)),  # 30
    (-79.27606, 0.12, None),
    (27.14052, 6.387, (1.59282, 68.62)),
    (-95.02558, 1.4, (1.90627, 37.37)),
    (21.58292, 11.494, None),
    (85.66741, 3.698, (1.54993, 45.64)),  # 35
    (-52.45877, 3.219, None),
    (-25.55472, 1.2, (1.82646, 45.35)),
    (-58.29488, 5.0, None),
    (INF, 2.0, (1.51633, 64.14)),
    (INF, 26.603, None),  # 40
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274698B2/example-5")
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
