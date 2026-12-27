"""US12724242B2/table-9: camera lens, 8 elements, 7.956 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.956 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -12.898, None),  # 1: stop
    (66.981, 1.3, (1.5891, 61.25)),
    (6.97, 3.14, None),
    (10.852, 1.315, (1.7552, 27.55)),
    (12.189, 6.754, None),  # 5
    (14.845, 5.141, (1.6192, 63.85)),
    (-13.07, 0.2, None),
    (17.41, 4.928, (1.497, 81.59)),
    (-8.378, 0.05, None),
    (-10.583, 0.25, (1.7618, 26.61)),  # 10
    (31.535, 1.441, None),
    (25.66, 0.8, (1.8513, 40.1)),
    (68311.732, 1.686, None),
    (31.282, 5.372, (1.734, 51.49)),
    (109.687, 1.541, None),  # 15
    (-10.854, 0.5, (1.8052, 25.48)),
    (-281.556, 0.199, None),
    (INF, 0.9, (1.5168, 64.21)),
    (INF, 0.199, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    6: (8.2388, -4.7605e-04, -1.5285e-05, 6.7999e-07, -6.7779e-08, 2.05e-09, -3.5635e-11, 3.4356e-13, -1.3188e-15, -2.2252e-15),
    7: (-0.15012, 3.0849e-05, -2.9007e-06, 3.7222e-07, -2.3188e-08, 1.0089e-09, -4.1172e-12, -4.4906e-13, -1.7248e-14, 9.701e-16),
    12: (18.275, 9.3322e-05, 1.3877e-05, -5.9836e-08, 3.1466e-11, -2.1374e-10, 2.2834e-12, 7.0198e-14, -1.1661e-15, -8.0521e-17),
    13: (-90.0, 4.6139e-04, 1.6877e-05, 1.3448e-07, -3.5222e-09, 1.054e-10, -4.7993e-12, -6.0343e-14, 4.8322e-15, -6.965e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12724242B2/table-9")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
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
