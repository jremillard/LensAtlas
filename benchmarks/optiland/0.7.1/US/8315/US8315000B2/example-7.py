"""Miniature camera lens, 4 elements, 5.65 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (3.60586, -0.023942, -0.00908604, 0.00494773, -0.00242591, 0.0),
    3: (0.796499, 0.00344276, 0.00491423, -0.000735909, -0.000391625, 0.0),
    4: (-1.16292, -0.0266997, 0.0133778, -0.00216304, 1.1788e-05, 0.0),
    5: (-2.74175, -0.00869543, 0.00761202, 0.000365857, -0.000416583, 0.0),
    6: (13.4604, 0.0174964, -0.0036024, 0.00258496, -0.000216375, 0.0),
    7: (-3.30935, -0.023416, 0.00524974, -0.000393672, 1.5204e-05, 8.511e-06),
    8: (6.21112, -0.0481274, 0.00812398, -0.000936988, 5.2209e-05, -2.099e-06),
    9: (-5.04126, -0.0265176, 0.00430754, -0.000563264, 3.8443e-05, -1.161e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.13, None),  # 1
    (31.348, 1.11, 1.497),
    (-2.513, 0.12, None),
    (2.821, 0.52, 1.92286),
    (1.887, 0.76, None),  # 5
    (-7.997, 2.18, 1.492),
    (-1.463, 0.1, None),
    (8.202, 1.01, 1.571),
    (1.431, 1.0, None),
    (INF, 0.1, 1.5163),  # 10
    (INF, 1.04, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8315000B2/example-7")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
