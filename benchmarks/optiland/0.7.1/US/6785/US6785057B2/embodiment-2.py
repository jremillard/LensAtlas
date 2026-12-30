"""Zoom lens, 6 elements, 5.84 to 16.05 mm, f/2.9 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d13
    1: (14.2, 6.12, 0.6959044),
    2: (7.11, 10.37, 0.6956493),
    3: (2.85, 17.4, 0.6818477),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.897722, -0.0004267753, 1.584805e-05, -2.595439e-07, 1.597127e-09),
    2: (-1.302062, 0.0004537918, 1.219269e-05, 4.610195e-07, -1.312182e-08),
    9: (-0.858221, 0.0009503975, 4.71345e-05, -6.622317e-05, 2.438356e-06),
    10: (-7.084744, 0.007852092, -0.0001797004, -2.113089e-05, -1.514149e-06),
}  # fmt: skip


def rows(d4, d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (24.521, 1.0, 1.80348),  # 1
        (4.5009, 2.24, None),
        (8.2926, 1.91, 1.92286),
        (14.3578, d4, None),
        (INF, 0.4, None),  # 5
        (5.4504, 3.38, 1.6968),
        (-5.4504, 0.56, 1.64769),
        (7.305, 0.2, None),
        (4.9983, 0.95, 1.50869),
        (6.1706, d10, None),  # 10
        (17.4663, 1.87, 1.48749),
        (-31.7154, 3.43, None),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785057B2/embodiment-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
