"""Miniature camera lens, 4 elements, 1.18 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.06  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-21.027, 1.2981, -28.632, 273.93, -5222.9, 43651.0, -204010.0, 0.0),
    3: (2.7762, -3.2661, 31.504, -747.45, 8522.4, -49381.0, 109290.0, 0.0),
    4: (-0.62733, -3.2723, 105.08, -1224.2, 9822.6, -46111.0, 96282.0, 0.0),
    5: (0.13085, -4.1811, 89.194, -907.5, 5539.7, -19120.0, 27411.0, 0.0),
    6: (82.408, 2.08, -11.654, 104.95, -2909.3, 30098.0, -139870.0, 248760.0),
    7: (-9.6359, 4.1197, -63.048, 583.84, -3207.3, 8157.9, -2041.0, -15524.0),
    8: (-9.3563, -0.17106, -60.61, 602.1, -3061.4, 7421.4, -6548.5, 0.0),
    9: (-4.601, -3.4598, 11.981, -29.286, 21.35, 43.158, -68.022, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.006, None),  # 1
    (1.008, 0.305, 1.54),
    (-0.916, 0.121, None),
    (-0.345, 0.155, 1.64),
    (-0.614, 0.03, None),  # 5
    (-3.996, 0.199, 1.54),
    (-0.526, 0.028, None),
    (0.72, 0.155, 1.64),
    (0.376, 0.362, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.127, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11333843B2/example-2")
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
