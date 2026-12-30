"""Video lens, 8 elements, 10.27 to 39 mm, f/1.94 to 1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16
    1: (22.24, 2.6, 7.3, 5.0, 6.666238),
    2: (8.358, 16.483, 4.87, 7.43, 6.664942),
    3: (2.0, 22.84, 5.395, 6.905, 6.665031),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -7.2502e-05, 8.8352e-07, -3.6552e-08),
    10: (0.0, -5.4744e-05, -5.1139e-07, 1.9014e-09),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (29.07, 1.5, 1.84666),  # 1
        (18.215, 1.3, None),
        (19.368, 4.4, 1.7725),
        (507.916, d4, None),
        (-166.667, 1.0, 1.7725),  # 5
        (8.621, 1.8, None),
        (10.914, 2.7, 1.84666),
        (15.534, d8, None),
        (INF, 2.0, None),
        (-43.609, 2.5, 1.7725),  # 10
        (-22.664, d11, None),
        (30.009, 1.6, 1.84666),
        (12.306, 4.6, 1.713),
        (-20.635, d14, None),
        (INF, 8.6, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5155630A/embodiment-2")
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
