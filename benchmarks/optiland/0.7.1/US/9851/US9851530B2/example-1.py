"""US9851530B2/example-1: camera lens, 12 elements, 35.018 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 35.018 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (96.55758, 3.152, (1.72916, 54.68)),  # 1
    (-192.45325, 0.1, None),
    (28.23376, 4.308, (1.80518, 25.42)),
    (15.68154, 3.142, None),
    (16.9414, 3.148, (1.91999, 19)),  # 5
    (19.78374, 4.588, None),
    (INF, 3.509, None),  # 7: stop
    (-25.31788, 0.888, (1.71247, 29.38)),
    (200.57373, 3.61, None),
    (-12.47483, 0.519, (1.87547, 21.23)),  # 10
    (-190.84226, 5.205, (1.74062, 53.94)),
    (-16.77576, 0.1, None),
    (-133.79642, 3.93, (2.00272, 19.32)),
    (-27.59366, 8.702, None),
    (33.22955, 6.644, (1.497, 81.61)),  # 15
    (-38.33609, 0.962, (1.80738, 47.26)),
    (-121.46428, 16.682, None),
    (36.16521, 3.266, (2.00001, 24.06)),
    (19.26489, 6.005, (1.497, 81.54)),
    (-585.2393, 2.0, None),  # 20
    (59.19452, 3.0, (1.516, 64.38)),
    (376.25883, 2.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 14.238, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9851530B2/example-1")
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
