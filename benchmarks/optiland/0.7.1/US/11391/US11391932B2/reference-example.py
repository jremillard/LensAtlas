"""Zoom lens, 19 elements, 4.58 to 178.99 mm, f/1.65 to 4.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.23  # no value depends on it

POSITIONS = {  # d8, d16, d17, d27, d30, d33
    1: (0.65, 47.8, 24.0, 2.8, 3.24, 5.882331),
    2: (38.37, 10.08, 9.84, 11.29, 8.92, 5.890451),
    3: (46.65, 1.8, 1.44, 19.74, 8.86, 5.930006),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-0.576587, -6.40334e-07, 6.47135e-08, -4.98319e-09, -6.0351e-11),
    21: (0.0, 5.88415e-05, 3.11596e-07, -2.18492e-08, 1.14066e-10),
}  # fmt: skip


def rows(d8, d16, d17, d27, d30, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (56.623, 1.5, 1.804),  # 1
        (35.27, 15.44, 1.497),
        (309.096, 0.15, None),
        (49.15, 1.33, 1.6968),
        (29.471, 4.7, 1.497),  # 5
        (46.181, 0.15, None),
        (32.027, 10.53, 1.497),
        (139.315, d8, None),
        (95.849, 0.72, 1.804),
        (8.842, 4.18, None),  # 10
        (-51.991, 0.52, 1.804),
        (17.109, 3.66, None),
        (-15.631, 0.51, 1.6968),
        (-283.354, 0.1, None),
        (53.07, 2.8, 1.85478),  # 15
        (-22.345, d16, None),
        (INF, d17, None),
        (14.928, 8.5, 1.497),
        (53.241, 3.69, None),
        (13.879, 4.5, 1.58313),  # 20
        (190.08, 0.7, None),
        (-79.501, 0.6, 1.74951),
        (10.848, 4.45, 1.497),
        (2155.993, 0.15, None),
        (24.368, 3.85, 1.497),  # 25
        (-14.465, 0.5, 1.6968),
        (-31.531, d27, None),
        (210.861, 2.34, 1.95906),
        (-14.204, 0.5, 1.91082),
        (8.477, d30, None),  # 30
        (13.62, 3.75, 1.60311),
        (-10.989, 0.5, 1.84666),
        (-15.965, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11391932B2/reference-example")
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
