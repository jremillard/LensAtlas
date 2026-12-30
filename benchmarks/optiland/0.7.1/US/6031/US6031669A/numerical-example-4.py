"""Zoom lens, 9 elements, 38.8037 to 121.8076 mm, f/4.1 to 9.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d13, d17
    1: (2.1349, 4.2006, 2.7064, 17.6295, 9.7948),
    2: (11.6864, 3.1533, 3.7537, 7.5562, 33.8711),
    3: (17.5309, 1.8837, 5.0233, 2.5116, 59.6989),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 1.8526e-05, 9.159e-08, -4.5208e-10, 4.8462e-12),
}  # fmt: skip


def rows(d3, d7, d9, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (55.8288, 4.27, 1.5186),  # 1
        (-36.3508, 1.256, 1.86074),
        (-59.4438, d3, None),
        (-20.7606, 1.13, 1.77279),
        (20.1086, 0.879, None),  # 5
        (20.4284, 2.888, 1.86074),
        (78.7337, d7, None),
        (72.6198, 2.135, 1.5168),
        (-25.7586, d9, None),
        (INF, 2.261, None),  # 10
        (48.1014, 3.767, 1.56384),
        (-11.4959, 1.13, 1.80458),
        (-23.2492, d13, None),
        (-90.8781, 3.391, 1.80458),
        (-30.1177, 4.395, None),  # 15
        (-13.9004, 1.381, 1.7481),
        (256.2249, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6031669A/numerical-example-4")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
