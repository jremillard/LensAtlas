"""Zoom lens, 13 elements, 3.41 to 32.69 mm, f/1.85 to 1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d10, d18, d23, d25
    1: (0.6, 16.94, 5.26, 2.7, 1.00161),
    2: (9.67, 7.87, 2.95, 5.01, 0.99882),
    3: (15.15, 2.39, 3.55, 4.41, 1.00116),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (-0.08559, -0.000180886, 0.00017593, -3.69722e-05, 8.94463e-07, 2.58142e-07, 2.23283e-08, 1.04457e-09, 3.97509e-11),
    17: (-0.41611, 0.0, -0.000154382, 0.0, -8.93857e-07, 0.0, -1.90435e-10, 0.0, -2.03563e-10),
    22: (-1.14922, 0.000395047, -0.000352626, 3.1743e-05, 1.19363e-06, -3.48725e-07, -5.41341e-08, -2.22051e-09, 2.47802e-10),
    23: (0.90133, 0.000297045, 3.32542e-05, 1.68202e-05, 9.37331e-07, 1.60475e-08, -1.42537e-08, -4.12792e-09, -7.0532e-10),
}  # fmt: skip


def rows(d5, d10, d18, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (49.461, 1.15, 1.8466),  # 1
        (22.487, 5.23, 1.62299),
        (-129.545, 0.1, None),
        (19.095, 3.44, 1.72915),
        (56.182, d5, None),  # 5
        (74.635, 0.6, 1.88299),
        (6.051, 2.54, None),
        (-8.451, 0.59, 1.7725),
        (6.502, 2.45, 1.8466),
        (-50.441, d10, None),  # 10
        (INF, 1.0, None),
        (17.702, 1.61, 1.62004),
        (-75.724, 0.97, None),
        (-26.992, 1.45, 1.68258),
        (-14.578, 0.58, 1.8348),  # 15
        (459.108, 0.7, None),
        (8.697, 1.19, 1.51007),
        (12.561, d18, None),
        (-436.227, 0.65, 1.8466),
        (12.492, 2.42, 1.48749),  # 20
        (-23.937, 0.1, None),
        (11.731, 3.28, 1.51537),
        (-11.181, d23, None),
        (INF, 14.95, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7692862B2/table-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
