"""US10061102B2/example-1: camera lens, 9 elements, 34.976 mm, f/1.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 34.976 / 1.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.98481, 6.942, (1.9165, 31.6)),  # 1
    (91.11936, 8.698, None),
    (39.43817, 4.091, (1.80809, 22.76)),
    (14.06533, 6.601, None),
    (INF, 9.721, None),  # 5: stop
    (-10.99802, 0.75, (1.92286, 20.88)),
    (-61.01086, 1.444, None),
    (-61.03421, 5.881, (1.6516, 58.55)),
    (-14.95599, 4.207, None),
    (-183.93957, 3.545, (1.89286, 20.36)),  # 10
    (-31.19526, 9.4, None),
    (35.97706, 6.554, (1.51633, 64.14)),
    (-40.62468, 0.75, (1.80518, 25.42)),
    (-260.78743, 20.873, None),
    (31.59658, 0.75, (1.84666, 23.78)),  # 15
    (16.68808, 6.851, (1.497, 81.54)),
    (-164.97752, 4.1, None),
    (INF, 1.431, (1.51633, 64.14)),
    (INF, 9.656, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10061102B2/example-1")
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
