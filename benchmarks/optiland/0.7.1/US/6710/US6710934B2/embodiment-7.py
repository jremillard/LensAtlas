"""Zoom lens, 7 elements, 8.21 to 23.63 mm, f/2.81 to 4.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (20.081, 8.267, 2.941, 1.410277),
    2: (7.262, 17.103, 2.31, 1.410956),
    3: (2.46, 25.583, 2.003, 1.414149),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.600402, -4.19472e-05, 2.69824e-07, -2.16852e-08, 1.36418e-10),
    6: (-3.536689, -3.34452e-05, -5.55785e-06, -1.43368e-07, 2.31754e-09),
    12: (84.603002, 9.73303e-05, -1.70802e-06, 5.1434e-08, 1.32618e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (199.2, 1.5, 1.8043),  # 1
        (7.015, 2.37, None),
        (12.76, 2.35, 1.847),
        (45.132, d4, None),
        (INF, 0.6, None),  # 5
        (10.455, 3.4, 1.5145),
        (-19.21, 0.44, None),
        (13.5, 2.4, 1.835),
        (-7.18, 0.6, 1.6727),
        (5.53, d10, None),  # 10
        (20.04, 2.55, 1.5145),
        (-54.5, d12, None),
        (INF, 3.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710934B2/embodiment-7")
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
