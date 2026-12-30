"""Telephoto lens, 3 elements, 27.5 mm, f/3.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (91.9551, 0.0028027, 5.3619e-05, -1.8042e-06, -9.0637e-06, 1.8296e-06, -1.8261e-07, 1.0492e-08, -3.2298e-10, 4.0706e-12),
    2: (70.022, 0.0034584, 7.3345e-05, -4.4813e-06, -8.2862e-06, 1.6042e-06, -1.4955e-07, 7.9861e-09, -2.2634e-10, 2.5801e-12),
    6: (-1.1705, 0.0050401, -0.00015748, -1.8659e-05, 2.4671e-06, -1.6902e-07, 7.7756e-09, -1.775e-10, 1.363e-12, -6.6769e-15),
    7: (-4.2959, -0.0026146, 0.00070185, -0.00011784, 1.3131e-05, -1.097e-06, 6.6728e-08, -2.6875e-09, 6.3927e-11, -6.8325e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-42.3287, 0.3, 1.546),  # 1
    (-35.9095, 2.5626, None),
    (INF, 0.5878, None),
    (-15.6105, 1.0056, 1.642),
    (-7.3544, 0.544, None),  # 5
    (-3.4382, 0.3, 1.666),
    (-3.8032, 6.7086, None),
    (INF, 0.21, 1.517),
    (INF, 21.098347, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11579407B2/table-15")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
