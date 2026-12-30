"""Zoom lens, 6 elements, 36 to 78 mm, f/4.1 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d9, d13
    1: (4.0, 5.129, 7.0, 42.87906),
    2: (12.908, 4.121, 4.0, 49.43206),
    3: (28.995, 3.0, 1.0, 56.18897),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.7231e-06, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 2.7378e-06, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -1.793e-06, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 1.2459e-06, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 1.1473e-05, 8.2346e-08, -3.9547e-12, -4.5996e-13, 1.3712e-15),
    8: (0.0, -1.3969e-05, -5.8404e-08, -1.1137e-10, -1.1804e-12, -2.0446e-14),
    10: (0.0, -2.9267e-05, -1.1504e-07, -9.5693e-10, -1.2897e-11, -1.0886e-13),
    11: (0.0, 3.1855e-05, 5.6476e-08, -1.5645e-09, -3.1069e-11, -2.7784e-13),
    12: (0.0, -4.516e-05, -1.9246e-07, -5.165e-09, -1.4756e-11, 7.3493e-14),
    13: (0.0, 1.5193e-06, 1.35e-08, 4.8974e-10, 3.0209e-12, 1.2523e-14),
}  # fmt: skip


def rows(d4, d8, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (32.022, 1.7, 1.846666),  # 1
        (25.464, 2.0, None),
        (29.277, 8.0, 1.671),
        (79.366, d4, None),
        (-369.615, 2.5, 1.7725),  # 5
        (11.289, 3.938, None),
        (18.855, 3.0, 1.78472),
        (30.698, d8, None),
        (INF, d9, None),
        (13.39, 8.0, 1.5168),  # 10
        (-23.279, 1.0, None),
        (32.005, 2.868, 1.84666),
        (16.512, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257135A/embodiment-22")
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
