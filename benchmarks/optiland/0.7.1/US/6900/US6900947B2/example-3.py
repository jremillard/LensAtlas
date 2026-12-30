"""Zoom lens, 8 elements, 3.7 to 11 mm, f/2.8 to 4.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.18  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (11.113, 3.264, 2.395, 1.401038),
    2: (4.73, 7.269, 2.146, 1.393555),
    3: (1.5, 14.682, 0.589, 1.350306),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.8465, 0.0010709, 1.5594e-06, 4.0992e-06, -1.4072e-07, 0.0),
    6: (-0.00361, -0.0010102, 0.00013282, -6.1751e-05, 8.9979e-06, 0.0),
    12: (-0.81426, -0.00022753, 2.2152e-05, -2.0494e-06, -2.4795e-07, 3.1566e-08),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (26.372, 0.8, 1.6935),  # 1
        (3.261, 1.306, None),
        (5.374, 1.643, 1.84666),
        (8.587, d4, None),
        (INF, 0.1, None),  # 5
        (6.44, 2.7, 1.58313),
        (21.791, 0.992, 1.8042),
        (-17.258, 0.8, 1.84666),
        (9.052, 0.461, None),
        (32.852, 1.185, 1.8042),  # 10
        (-8.295, d11, None),
        (8.698, 1.151, 1.5251),
        (40.251, d13, None),
        (INF, 1.7, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6900947B2/example-3")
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
