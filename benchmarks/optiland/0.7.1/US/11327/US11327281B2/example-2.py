"""Zoom lens, 23 elements, 35 to 139.97 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d17, d25, d30, d35, d37, d41
    1: (0.84, 44.1, 0.98, 30.19, 16.26, 14.47, 8.0115),
    2: (6.0, 18.67, 3.38, 24.72, 9.1, 15.83, 37.152671),
    3: (11.16, 1.69, 0.4, 15.82, 1.5, 21.28, 62.970338),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -3.14899e-06, -2.40032e-09, -5.67768e-12, 1.22341e-14, -2.60988e-17),
    35: (0.0, 2.04538e-06, -8.93361e-10, -1.98997e-12, 3.99705e-15, -3.30689e-18),
    38: (0.0, -4.90183e-06, 8.63226e-09, -1.02883e-10, 3.50247e-13, -3.9193e-16),
    39: (0.0, -2.68152e-06, 4.04002e-09, -3.68066e-11, 1.25329e-13, -1.29943e-16),
}  # fmt: skip


def rows(d9, d17, d25, d30, d35, d37, d41):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (-536.628, 2.5, 1.90366),  # 1
        (43.687, 15.85, 1.59349),
        (1251.007, 0.15, None),
        (133.159, 5.2, 1.85478),
        (-3274.077, 0.15, None),  # 5
        (70.916, 5.75, 1.72916),
        (274.015, 0.15, None),
        (48.645, 10.15, 1.72916),
        (-1552.696, d9, None),
        (-419.683, 1.55, 1.95375),  # 10
        (24.06, 7.43, None),
        (-85.124, 1.3, 1.90043),
        (40.686, 10.52, 1.8081),
        (-42.061, 0.11, None),
        (-45.127, 1.3, 1.72916),  # 15
        (-1163.193, 2.98, 1.854),
        (-447.305, d17, None),
        (INF, 0.4, None),
        (89.837, 7.21, 2.0509),
        (-109.514, 0.15, None),  # 20
        (467.92, 4.84, 1.497),
        (-103.489, 1.4, 1.89286),
        (1008.286, 1.21, None),
        (189.964, 5.99, 1.43875),
        (-117.052, d25, None),  # 25
        (-340.95, 1.05, 1.84666),
        (94.078, 2.3, 1.92286),
        (264.828, 6.51, None),
        (-34.781, 1.0, 1.85478),
        (-87.969, d30, None),  # 30
        (61.684, 11.8, 1.43875),
        (-52.128, 0.15, None),
        (60.182, 13.59, 1.497),
        (-36.766, 1.8, 1.854),
        (-82.61, d35, None),  # 35
        (97.73, 1.0, 1.85478),
        (48.957, d37, None),
        (-39.017, 1.7, 1.854),
        (-264.04, 2.34, None),
        (-58.047, 4.95, 1.92286),  # 40
        (-31.487, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11327281B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
