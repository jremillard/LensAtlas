"""Zoom lens, 9 elements, 5.81 to 17.4 mm, f/2.17 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d7, d15, d19, d21
    1: (4.02, 7.98, 2.96, 1.0, 0.609844),
    2: (1.66, 5.58, 1.01, 7.71, 0.609427),
    3: (1.69, 0.8, 0.55, 12.93, 0.582582),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (12.1465, -0.00399646, -0.000224782, 9.20299e-06, -3.28205e-06),
    15: (0.331649, 0.000471148, -9.90586e-05, 9.47969e-06, -1.90976e-06),
    16: (-4707610.0, 0.00760243, -0.000159383, 0.000136597, -6.9402e-06),
    17: (-3933610.0, 0.00598738, 0.000526927, -8.1347e-05, 4.19792e-05),
}  # fmt: skip


def rows(d4, d7, d15, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (22.207, 0.8, 1.696797),  # 1
        (10.567, 2.5, None),
        (INF, 6.5, 1.696797),
        (INF, d4, None),
        (-17.86, 0.7, 1.696797),  # 5
        (22.922, 1.4, 1.834),
        (-37.907, d7, None),
        (INF, 0.7, None),
        (5.861, 1.7, 1.733997),
        (16.392, 0.4, None),  # 10
        (-13.982, 1.7, 1.719995),
        (-3.927, 0.6, 1.800999),
        (-33.158, 0.2, None),
        (14.057, 2.0, 1.48749),
        (-4.784, d15, None),  # 15
        (1044.095, 1.2, 1.49171),
        (-2467.527, 0.7, None),
        (-3.634, 0.7, 1.729157),
        (-13.932, d19, None),
        (INF, 0.6, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7248418B2/example-2")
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
