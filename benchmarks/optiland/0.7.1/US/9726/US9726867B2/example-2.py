"""US9726867B2/example-2: wide-angle lens, 10 elements, 4.14 mm, f/1.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 4.14 / 1.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.7341, 1.1054, (1.58313, 59.38)),  # 1
    (13.0911, 6.1336, None),
    (110.4658, 1.1, (1.63854, 55.38)),
    (10.8817, 10.6009, None),
    (-31.0454, 2.7725, (1.497, 81.54)),  # 5
    (17.6271, 2.6615, (1.69895, 30.13)),
    (263.9315, 14.5117, None),
    (INF, 8.6343, None),  # 8: stop
    (18.6916, 1.4475, (1.58313, 59.46)),
    (33.872, 0.2671, None),  # 10
    (17.2484, 4.6397, (1.497, 81.54)),
    (-17.2484, 0.1, None),
    (-66.8501, 0.71, (1.48749, 70.23)),
    (8.1704, 4.7447, (1.497, 81.54)),
    (-19.1018, 0.1001, None),  # 15
    (38.6208, 0.71, (1.801, 34.97)),
    (7.2863, 5.0, (1.497, 81.54)),
    (-123.346, 5.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 5.6484, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    9: (1.0020286, 0.0, 4.9313365e-05, -1.3890819e-05, -1.696258e-06, 1.2139815e-06, -2.4774312e-07, -1.0428084e-08, 2.8732969e-09),
    10: (5.0276367, 3.1583495e-19, 2.5757255e-04, -3.5694604e-05, 4.470471e-06, 1.0285347e-06, -4.2314109e-07, 1.904526e-08, 1.507889e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9726867B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
