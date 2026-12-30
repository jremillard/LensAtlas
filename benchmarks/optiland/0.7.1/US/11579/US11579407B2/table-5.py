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
    1: (99.0, 0.0014997, 0.0015998, -0.00037653, 3.8689e-05, -1.217e-06, -1.3425e-07, 1.5738e-08, -6.3833e-10, 9.5334e-12),
    2: (99.0, 0.00051692, 0.0025014, -0.00059174, 6.659e-05, -3.0652e-06, -1.0706e-07, 1.9882e-08, -8.9467e-10, 1.4168e-11),
    4: (-3.554, 0.0004182, 0.00077404, -0.00022635, 3.5778e-05, -3.4967e-06, 2.1543e-07, -8.1367e-09, 1.7186e-10, -1.554e-12),
    5: (-1.0613, -0.0031286, 0.00054574, -0.00014096, 2.5731e-05, -3.0101e-06, 2.2157e-07, -9.8565e-09, 2.3949e-10, -2.4061e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-400.0, 0.3, 1.546),  # 1
    (-1497.2681, 0.6962, None),
    (INF, 0.025, None),
    (4.6683, 1.6791, 1.666),
    (3.2023, 1.3181, None),  # 5
    (12.2072, 1.1815, 1.642),
    (-22.7174, 5.6239, None),
    (INF, 0.21, 1.517),
    (INF, 18.915907, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11579407B2/table-5")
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
