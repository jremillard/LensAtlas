"""Zoom lens, 11 elements, 4.45 to 12.7 mm, f/2.7 to 2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d8, d17, d21, d23
    1: (1.5, 10.824, 1.112, 2.53, 1.198689),
    2: (3.907, 3.774, 7.313, 0.971, 1.19825),
    3: (1.412, 1.0, 12.854, 0.7, 1.196582),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00028635, 1.5667e-05, -5.7168e-07),
    4: (0.0, -0.00017053, 8.0129e-06, -9.4476e-07),
    17: (0.0, 0.0014359, 1.9756e-05, 2.432e-06),
    18: (0.0, -0.0014772, -2.823e-05, 3.9925e-06),
    19: (0.0, -0.0012532, -1.5384e-05, 2.8984e-06),
}  # fmt: skip


def rows(d4, d8, d17, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (11.274, 1.0, 1.7433),  # 1
        (5.143, 3.5, None),
        (302.871, 1.8, 1.522),
        (-39.78, d4, None),
        (-20.0, 0.8, 1.63854),  # 5
        (10.669, 0.8, None),
        (12.45, 1.55, 1.84666),
        (48.662, d8, None),
        (INF, 0.6, None),
        (11.059, 1.807, 1.7725),  # 10
        (137.002, 0.1, None),
        (7.339, 2.8, 1.7545),
        (-37.431, 0.01, 1.514),
        (-37.431, 0.712, 1.84666),
        (6.744, 1.282, None),  # 15
        (9.773, 1.5, 1.522),
        (33.228, d17, None),
        (22.508, 1.0, 1.5834),
        (8.706, 0.773, None),
        (53.706, 1.801, 1.7859),  # 20
        (-10.576, d21, None),
        (INF, 2.0, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6721106B2/example-3")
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
