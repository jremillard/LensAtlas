"""Zoom lens, 14 elements, 1 to 32.912 mm, f/3.5 to 7.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d21, d24, d28
    1: (0.15757, 6.00017, 0.33848, 2.23541, 0.181447),
    2: (5.17089, 1.70681, 3.21853, 1.60096, 0.181444),
    3: (9.19724, 0.38458, 3.12792, 3.2699, 0.181446),
}

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -0.0121411, -0.00311751),
    13: (0.0, -0.0122432, -0.000731472),
    15: (-0.2902, -0.00958411, 0.0),
    16: (0.0, 0.0201896, -0.00197926),
    25: (2.2882, -0.0065382, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (17.30731, 0.21445, 1.85026),  # 1
        (8.20516, 0.81264, 1.497),
        (-54.40637, 0.02257, None),
        (8.16855, 0.59819, 1.603),
        (59.30568, d5, None),  # 5
        (16.23347, 0.11287, 1.83481),
        (1.53193, 0.80587, None),
        (-2.81111, 0.11287, 1.83481),
        (20.5414, 0.02257, None),
        (4.42377, 0.48533, 1.92286),  # 10
        (-4.48371, 0.11287, None),
        (-2.90243, 0.11287, 1.7433),
        (-60.00784, d13, None),
        (INF, 0.15801, None),
        (1.50262, 0.56433, 1.61881),  # 15
        (-6.7184, 0.02257, None),
        (3.52986, 0.38375, 1.497),
        (-6.42953, 0.09029, 1.881),
        (1.33738, 0.09932, None),
        (1.94854, 0.42889, 1.497),  # 20
        (-3.57352, d21, None),
        (3.0964, 0.32731, 1.7552),
        (-27.06478, 0.09029, 1.834),
        (1.75812, d24, None),
        (2.44724, 0.47404, 1.5311),  # 25
        (45.14673, 0.13544, None),
        (INF, 0.1761, 1.5168),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10754130B2/example-2")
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
