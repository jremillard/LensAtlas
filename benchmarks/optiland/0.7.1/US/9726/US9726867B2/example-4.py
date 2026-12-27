"""US9726867B2/example-4: wide-angle lens, 10 elements, 4.16 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 4.16 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.7869, 1.1998, (1.58313, 59.38)),  # 1
    (12.4808, 6.4967, None),
    (403.31, 1.1042, (1.62041, 60.29)),
    (12.2516, 8.1915, None),
    (-54.9632, 3.2327, (1.59522, 67.74)),  # 5
    (14.5682, 4.1983, (1.7495, 35.28)),
    (-33.296, 0.2999, None),
    (-23.9469, 0.8, (1.717, 47.92)),
    (-349.0909, 14.63, None),
    (INF, 8.4727, None),  # 10: stop
    (12.8129, 3.3474, (1.497, 81.61)),
    (-102.2554, 0.7274, None),
    (256.7987, 0.7102, (1.48749, 70.23)),
    (8.9999, 5.5462, (1.497, 81.54)),
    (-15.4159, 0.2194, None),  # 15
    (24.9887, 0.8334, (1.801, 34.97)),
    (7.5482, 4.2582, (1.497, 81.54)),
    (-93.3786, 7.1084, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 5.3346, None),  # 20
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    8: (0.6108197, 1.4270929e-05, -2.7900525e-06, -1.5553082e-07, 1.1794428e-07, -4.7051041e-09, -1.2658749e-09, 8.5040811e-11),
    9: (3.5489876, 7.1190181e-06, -2.5973947e-06, -1.938961e-07, 1.0841423e-07, -1.4409977e-09, -1.2427174e-09, 5.1002719e-11),
    11: (0.4904083, -5.324666e-05, -4.8042049e-05, 1.1995285e-05, -1.753133e-06, 9.9307511e-08, -1.7491619e-09, -6.0392098e-10),
    12: (-21.203289, 1.8317645e-04, -5.6955866e-05, 1.3086312e-05, -1.1509988e-06, -4.7496322e-08, 6.6934664e-09, -3.1180552e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9726867B2/example-4")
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
