"""Zoom lens, 7 elements, 11.0001 to 35.4498 mm, f/2.1697 to 5.0532. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.55  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14, d19
    1: (25.869, 3.223, 5.79, 5.045, 0.023739),
    2: (11.254, 4.69, 13.873, 4.644, -0.016374),
    3: (2.7, 3.66, 29.103, 3.6, -0.041933),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.83319e-05, 3.15801e-07, -1.45353e-09, 2.65225e-12),
    2: (0.0, -3.39541e-05, 2.14132e-07, 1.36911e-10, -3.86307e-12),
    6: (0.0, -4.21694e-05, 8.44814e-07, -1.83608e-08, 7.71375e-10),
    7: (0.0, 2.07416e-05, 1.38833e-06, -1.19613e-08, 9.04958e-10),
    11: (0.0, 5.19941e-05, 2.21802e-06, 1.94324e-08, -3.25262e-10),
    12: (0.0, 0.000224462, 3.68776e-06, 5.0145e-08, -1.19309e-09),
    13: (0.0, 2.94109e-05, -5.33553e-08, -1.25101e-08, 1.34971e-10),
    14: (0.0, 7.3162e-05, -8.70522e-07, -5.5416e-09, 1.15957e-10),
}  # fmt: skip


def rows(d4, d10, d12, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-110.454, 0.5, 1.851348),  # 1
        (15.03499, 3.9411, None),
        (21.49011, 2.1157, 2.0027),
        (39.67512, d4, None),
        (INF, 0.0, None),  # 5
        (11.75962, 3.0547, 1.77376),
        (94.45513, 0.1002, None),
        (16.30057, 3.77, 1.83481),
        (-21.0978, 0.86, 1.7552),
        (6.94401, d10, None),  # 10
        (9.579, 3.45, 1.5346),
        (13.32798, d12, None),
        (62.62126, 3.05, 1.592014),
        (-24.8983, d14, None),
        (INF, 0.3, 1.516798),  # 15
        (INF, 0.15, None),
        (INF, 0.5, 1.556708),
        (INF, 1.0, None),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8879163B2/embodiment-2")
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
