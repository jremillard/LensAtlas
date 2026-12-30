"""Zoom lens, 12 elements, 5.51 to 49.971 mm, f/1.85 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d10, d14, d16, d24
    1: (0.9, 17.713, 7.634, 2.229, 2.493),
    2: (12.463, 6.151, 3.324, 6.538, 2.493),
    3: (17.813, 0.8, 8.245, 1.618, 2.493),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.8791, 1.6265e-05, -1.5272e-06, 8.0818e-08, -7.6494e-10),
    15: (0.8494, -7.289e-05, 2.5022e-06, -4.9074e-08, 5.5713e-10),
    16: (0.0, 7.9265e-05, 1.0623e-06, 0.0, 0.0),
    19: (-5.0, 0.00043825, -8.2652e-06, 1.2196e-07, -2.1059e-09),
    20: (0.0, 4.9138e-05, -2.9193e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d16, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (50.129, 0.8, 1.92286),  # 1
        (24.1049, 2.787, 1.755),
        (561.1862, 0.2, None),
        (23.7975, 1.83, 1.8042),
        (87.2245, d5, None),  # 5
        (87.2245, 0.4, 1.883),
        (9.1279, 1.719, None),
        (-9.856, 0.4, 1.835),
        (10.877, 1.583, 1.92286),
        (-72.5778, d10, None),  # 10
        (INF, 1.7, None),
        (24.4842, 4.359, 1.6935),
        (-6.9908, 0.6, 1.834),
        (-36.6545, d14, None),
        (19.3363, 2.719, 1.48749),  # 15
        (-14.3481, d16, None),
        (400.6132, 0.5, 1.788),
        (14.0404, 1.774, None),
        (11.1111, 3.5, 1.6935),
        (-22.562, 2.4, None),  # 20
        (-17.6972, 0.5, 1.92286),
        (INF, 4.192, None),
        (INF, 2.05, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116489B2/example-2")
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
