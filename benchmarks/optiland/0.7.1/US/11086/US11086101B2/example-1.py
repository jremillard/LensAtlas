"""US11086101B2/example-1: wide-angle lens, 11 elements, 6.235 mm, f/1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 6.235 / 1.94

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.13694, 3.467, (1.51633, 64.14)),  # 1
    (124.45732, 0.2, None),
    (23.0364, 1.3, (1.8919, 37.13)),
    (7.31853, 3.712, None),
    (-135.32806, 1.1, (1.89201, 38.8)),  # 5
    (11.22917, 3.748, None),
    (14.46206, 4.102, (1.7086, 44.63)),
    (-21.79582, 0.2, None),
    (43.5763, 0.9, (1.82909, 45.09)),
    (9.33435, 1.07, None),  # 10
    (25.47988, 2.253, (1.83363, 23.32)),
    (-54.41039, 4.616, None),
    (INF, 5.5, None),  # 13: stop
    (24.76426, 3.0, (1.65764, 58.62)),
    (-19.26604, 0.2, None),  # 15
    (25.53764, 0.92, (1.79229, 25.39)),
    (10.82997, 0.776, None),
    (21.25506, 5.01, (1.7267, 55.17)),
    (-8.94484, 0.9, (1.83814, 26.53)),
    (-48.45378, 0.805, None),  # 20
    (62.60746, 2.3, (1.80783, 47.22)),
    (-72.15691, 5.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 6.513, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11086101B2/example-1")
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
