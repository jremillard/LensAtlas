"""Zoom lens, 7 elements, 9.04 to 26.93 mm, f/2.8 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d8, d9, d13, d15, d17
    1: (1.1531, 19.6098, 13.4153, 2.4188, 2.0, 14.92112),
    2: (10.2583, 7.4221, 9.2369, 3.9308, 4.0, 15.916316),
    3: (21.9662, 2.5, 2.0, 8.618, 14.2771, 8.882042),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00017594, -1.5213e-06, -1.7058e-08, -1.5577e-10),
    14: (0.0, -0.00010902, 5.7701e-08, -1.0359e-10, 6.0403e-11),
}  # fmt: skip


def rows(d2, d8, d9, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (41.1141, 4.7904, 1.49216),  # 1
        (-664.4147, d2, None),
        (32.3483, 1.6, 1.49216),
        (10.4358, 8.7931, None),
        (-24.1092, 2.0, 1.49216),  # 5
        (20.2995, 1.4357, None),
        (17.0475, 2.0, 1.58423),
        (41.4263, d8, None),
        (INF, d9, None),
        (8.5729, 5.4175, 1.49216),  # 10
        (-16.694, 0.15, None),
        (-29.1412, 0.98, 1.58423),
        (9.3322, d13, None),
        (14.542, 3.5252, 1.49216),
        (-22.7125, d15, None),  # 15
        (INF, 0.8, 1.48749),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6545714B1/example-2")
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
