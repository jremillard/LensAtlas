"""Zoom lens, 9 elements, 7.4 to 21.3 mm, f/2.8 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d7, d16, d22
    1: (15.5716, 9.5, 6.7504, 1.027208),
    2: (1.0, 9.5, 13.173, 1.026657),
    3: (1.0, 2.0, 22.6956, 1.019681),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.9, 0.00012731, 1.3432e-06, -7.3559e-09, 1.3054e-10),
    9: (0.0, -0.00011327, -1.12e-06, 1.6579e-08, -7.0021e-10),
    17: (0.0, -2.5282e-05, 1.9286e-06, -4.8517e-08, 5.5036e-10),
}  # fmt: skip


def rows(d6, d7, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (26.0783, 1.5, 1.74014),  # 1
        (7.6961, 5.8, None),
        (-155.8785, 0.9, 1.58913),
        (31.7824, 0.55, None),
        (16.8801, 2.2, 1.80518),  # 5
        (44.0584, d6, None),
        (INF, d7, None),
        (INF, 1.9, None),
        (8.8511, 2.45, 1.6935),
        (-166.6376, 0.1, None),  # 10
        (13.4713, 2.3, 1.713),
        (-13.4713, 0.9, 1.8044),
        (6.8062, 0.8, None),
        (22.1392, 0.9, 1.834),
        (6.5885, 2.45, 1.60311),  # 15
        (-34.6543, d16, None),
        (17.0899, 2.4, 1.58313),
        (46.4912, 1.8, None),
        (INF, 2.76, 1.4585),
        (INF, 1.441, None),  # 20
        (INF, 0.5, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6771430B2/example-4")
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
