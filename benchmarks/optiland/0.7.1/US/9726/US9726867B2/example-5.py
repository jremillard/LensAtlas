"""US9726867B2/example-5: wide-angle lens, 10 elements, 4.09 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 4.09 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.7699, 1.3146, (1.71299, 53.87)),  # 1
    (12.1207, 5.8219, None),
    (65.5408, 1.1307, (1.62041, 60.29)),
    (11.8566, 8.378, None),
    (-62.2035, 3.5325, (1.59522, 67.74)),  # 5
    (14.2879, 4.344, (1.7495, 35.28)),
    (-34.39, 0.2916, None),
    (-22.3051, 1.0847, (1.717, 47.92)),
    (-293.9954, 14.7989, None),
    (INF, 8.4649, None),  # 10: stop
    (13.1546, 3.3051, (1.497, 81.61)),
    (-96.4129, 0.7237, None),
    (300.4382, 0.71, (1.48749, 70.23)),
    (8.9984, 5.6574, (1.497, 81.54)),
    (-14.9174, 0.1498, None),  # 15
    (26.69, 0.9931, (1.801, 34.97)),
    (7.774, 4.2079, (1.497, 81.54)),
    (-82.4609, 7.1084, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 5.4125, None),  # 20
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    8: (-1.36777651, 1.094241e-04, -1.9063239e-05, 6.8187844e-07, 6.2129908e-07, -9.2366784e-08, -2.9226259e-09, 6.9715323e-10),
    9: (3.6198668, 1.2179437e-04, -2.6473859e-05, 3.4330657e-06, 1.6002858e-07, -7.2804966e-08, 1.5322403e-09, 2.0178266e-10),
    11: (0.4897634, -7.3730815e-05, -3.718632e-05, 1.1311053e-05, -1.9469049e-06, 1.2331748e-07, -2.2801119e-09, -5.7214951e-10),
    12: (-18.500925, 1.5411423e-04, -3.8875354e-05, 1.0504451e-05, -1.1725287e-06, -1.7561052e-08, 4.6579345e-09, -2.4510441e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9726867B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
