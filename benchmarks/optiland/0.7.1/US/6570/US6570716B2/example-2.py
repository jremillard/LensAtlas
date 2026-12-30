"""Zoom lens, 8 elements, 29.02 to 101.537 mm, f/5.79 to 13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.16, 6.81),
    2: (5.6, 32.12),
    3: (1.63, 78.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.33247e-05, 8.59472e-07, -7.19877e-10, 2.18915e-11),
    8: (0.0, 3.68786e-05, 1.03343e-06, -1.38753e-08, 2.41611e-10),
    10: (25.751, 6.86747e-05, 1.28731e-07, 1.71962e-09, 3.38838e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-17.894, 1.5, 1.804),  # 1
        (9.602, 4.59, 1.70154),
        (-140.027, 0.2, None),
        (15.781, 1.3, 1.69895),
        (10.298, 3.87, 1.48749),  # 5
        (-118.734, 1.62, None),
        (25.046, 3.31, 1.58313),
        (-22.365, 1.0, None),
        (INF, d9, None),
        (-65.208, 1.8, 1.52542),  # 10
        (-72.294, 0.6, None),
        (-72.294, 2.7, 1.64769),
        (-27.718, 3.8, None),
        (-10.612, 1.52, 1.741),
        (-104.259, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6570716B2/example-2")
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
