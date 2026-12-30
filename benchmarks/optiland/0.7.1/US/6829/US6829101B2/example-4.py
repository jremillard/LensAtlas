"""Zoom lens, 11 elements, 6.39642 to 62.69469 mm, f/2.791 to 3.6078. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d11, d12, d18, d20
    1: (1.0, 23.39496, 5.18696, 3.94257, 4.87221),
    2: (13.02304, 11.37193, 0.97626, 5.33431, 7.69115),
    3: (22.19501, 2.2, 0.8, 10.93395, 2.26774),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.9665, 6.2484e-05, 3.114e-07, 7.2537e-09, 0.0),
    19: (0.4582, -0.00014134, -2.6646e-05, 1.7736e-06, -5.1345e-08),
    20: (29.8614, -0.00010841, -2.6708e-05, 1.7081e-06, -4.3709e-08),
}  # fmt: skip


def rows(d6, d11, d12, d18, d20):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (46.2398, 1.8, 1.84666),  # 1
        (30.7754, 0.16, None),
        (31.6906, 6.15, 1.497),
        (-390.6903, 0.15, None),
        (25.5787, 4.25, 1.618),  # 5
        (88.2493, d6, None),
        (98.0703, 1.1, 1.883),
        (8.1048, 4.2, None),
        (-24.3003, 0.85, 1.51742),
        (9.9255, 3.55, 1.84666),  # 10
        (56.1004, d11, None),
        (INF, d12, None),
        (7.7319, 3.5, 1.58913),
        (-9.9174, 0.8, 1.7725),
        (-21.1212, 0.2, None),  # 15
        (9.5539, 2.2, 1.497),
        (-26.0741, 0.8, 1.72047),
        (5.0712, d18, None),
        (12.858, 2.9, 1.58913),
        (-35.2494, d20, None),  # 20
        (INF, 1.2, 1.51633),
        (INF, 1.1, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2001, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829101B2/example-4")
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
