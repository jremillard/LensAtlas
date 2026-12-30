"""Zoom lens, 13 elements, 4.71 to 96.48 mm, f/1.69 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d19, d24
    1: (0.85, 26.36, 8.81, 6.92),
    2: (25.9, 1.3, 13.46, 2.27),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (0.1834651, -0.0034142158, 0.00033718902, 3.0667916e-05, 9.7852239e-07, -7.9667976e-07, -2.8032428e-07, -1.6873438e-08, 2.0276777e-08),
    14: (0.146845, -0.0036713606, 0.0001609411, 1.6468667e-05, -1.5113898e-06, -8.7330474e-07, -2.3811082e-07, -3.1285245e-08, 2.1279064e-08),
    16: (-0.469643, 0.0005465781, -0.00011938905, 6.7505799e-06, 3.1933226e-06, 3.1570612e-08, -5.4043454e-08, -1.2311295e-08, 2.3165814e-09),
    17: (0.022169, 0.00084494605, -0.0001925089, 2.5423008e-05, 4.21386e-06, -2.4208687e-07, -1.5134457e-07, 6.7220583e-09, 1.7744574e-09),
}  # fmt: skip


def rows(d7, d14, d19, d24):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (46.6251, 1.4, 1.92286),  # 1
        (29.5216, 5.01, 1.497),
        (89.5699, 0.1, None),
        (38.3596, 3.5, 1.713),
        (119.2326, 0.1, None),  # 5
        (31.0, 3.4, 1.713),
        (71.9969, d7, None),
        (65.8075, 0.7, 1.883),
        (5.7106, 3.3, None),
        (-30.1825, 0.71, 1.90366),  # 10
        (13.239, 2.8, 1.92286),
        (-30.5807, 0.1, None),
        (24.4242, 0.9, 1.56865),
        (16.0, d14, None),
        (INF, 1.4, None),  # 15
        (10.5349, 3.5, 1.80348),
        (131.0664, 0.22, None),
        (10.3165, 0.64, 1.94595),
        (7.1991, d19, None),
        (20.1979, 3.21, 1.62299),  # 20
        (-11.487, 0.68, 1.84666),
        (-48.3822, 0.1, None),
        (145.331, 1.95, 1.48749),
        (-22.697, d24, None),
        (INF, 1.61, 1.5168),  # 25
        (INF, 1.36, None),
        (INF, 0.32, 1.5168),
        (INF, 1.31, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9069155B2/example-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
