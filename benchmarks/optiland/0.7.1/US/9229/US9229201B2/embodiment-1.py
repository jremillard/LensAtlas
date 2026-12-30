"""Infrared lens, 4 elements, 3.03 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0811, 0.0023362, -0.00012134, 2.503e-06, -2.4976e-08, 7.9173e-11, -5.4554e-13, 1.6517e-14),
    2: (-0.6338, 0.0043314, 0.00017707, -4.2477e-05, 2.1039e-06, -4.3143e-08, -7.1926e-11, -1.9559e-11),
    3: (-0.3649, -0.0017167, -4.8984e-05, -5.4706e-06, 2.5763e-08, -6.0404e-09, -6.6963e-11, 4.28e-11),
    4: (-0.4237, -0.00017078, -7.2242e-06, -3.5677e-07, 3.4687e-08, -6.5824e-10, -8.8487e-12, 2.066e-13),
    10: (164.1206, -0.0044378, -2.3426e-05, -2.2179e-05, 1.7702e-06, 4.3139e-09, 3.021e-10, -8.5061e-11),
    11: (-5.7634, -0.0015712, -0.00015702, 1.1127e-05, -2.2575e-07, 1.8733e-08, -4.5588e-10, 3.6891e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.3542, 1.5, 1.5222),  # 1
    (3.1964, 6.3628, None),
    (-5.7885, 4.575, 1.5222),
    (-5.449, 0.0919, None),
    (INF, 0.0832, None),  # 5
    (INF, 0.7, 1.5098),
    (INF, 0.1264, None),
    (7.1267, 3.6, 1.7915),
    (-145.1524, 3.1342, None),
    (-49.795, 1.85, 1.5695),  # 10
    (-5.7482, 0.9399, None),
    (INF, 0.75, 1.5098),
    (INF, 1.19, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9229201B2/embodiment-1")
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
