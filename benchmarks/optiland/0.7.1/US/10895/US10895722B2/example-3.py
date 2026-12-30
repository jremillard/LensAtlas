"""Zoom lens, 18 elements, 24.72 to 131 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d20, d25, d28, d30, d32
    1: (0.7, 18.61, 8.09, 1.5, 15.19, 0.5, 13.5),
    2: (25.31, 7.01, 3.83, 2.34, 19.61, 7.37, 24.03),
    3: (49.5, 2.5, 1.0, 1.5, 26.29, 11.86, 28.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.79357e-07, 3.22785e-08, -9.68674e-11, 1.16477e-13),
    7: (0.0, -3.28962e-06, 3.96021e-08, 0.0, 0.0),
    17: (0.0, -1.17933e-06, -1.29723e-08, -1.76069e-11, -4.1823e-14),
    25: (0.0, 1.90607e-05, 9.25597e-09, -2.78303e-11, 4.15978e-13),
    28: (0.0, -9.94405e-07, -4.67833e-09, 3.39269e-11, -1.85752e-13),
}  # fmt: skip


def rows(d5, d12, d20, d25, d28, d30, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (224.719, 2.1, 1.8081),  # 1
        (102.98, 5.57, 1.6516),
        (984.417, 0.15, None),
        (74.504, 6.19, 1.6516),
        (333.377, d5, None),  # 5
        (73.051, 1.5, 1.854),
        (19.43, 6.48, None),
        (-127.74, 1.2, 1.83481),
        (16.66, 7.19, 1.85478),
        (-112.531, 1.79, None),  # 10
        (-27.664, 1.2, 1.6516),
        (-215.194, d12, None),
        (INF, 0.39, None),
        (29.749, 5.05, 1.59522),
        (-174.694, 0.15, None),  # 15
        (42.985, 3.69, 1.76802),
        (-394.873, 2.77, None),
        (-39.498, 1.2, 1.95375),
        (18.712, 7.29, 1.738),
        (-697.962, d20, None),  # 20
        (27.19, 5.96, 1.59522),
        (-172.44, 0.15, None),
        (32.277, 1.1, 1.95375),
        (16.349, 8.09, 1.62263),
        (-100.416, d25, None),  # 25
        (-651.346, 3.96, 1.95375),
        (-29.29, 1.5, 1.854),
        (64.019, d28, None),
        (-17.962, 1.4, 1.755),
        (-43.617, d30, None),  # 30
        (126.723, 3.35, 2.00069),
        (-182.951, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10895722B2/example-3")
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
