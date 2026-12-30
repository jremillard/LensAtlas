"""Zoom lens, 17 elements, 15.45 to 33.95 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.77  # no value depends on it

POSITIONS = {  # d8, d17, d22, d28, d30
    1: (32.66, 1.5, 7.19, 3.889, 18.066916),
    2: (9.394, 5.658, 3.032, 19.76, 18.070112),
    3: (0.5, 7.19, 1.5, 34.93, 18.058644),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0745, -1.57852e-06, 2.55869e-09, -1.24755e-12, 2.99043e-16),
    2: (-0.7175, -5.25879e-06, 2.99379e-09, -1.07006e-13, 2.38338e-15),
    9: (0.0, -3.4438e-06, 6.36234e-10, 0.0, 0.0),
    21: (-0.4023, -1.14555e-08, -6.90561e-09, 2.24606e-11, -2.11799e-15),
    25: (0.0, 8.46457e-06, -1.83245e-09, 1.13124e-11, -6.67256e-14),
    29: (0.0, 1.35371e-05, -4.85133e-08, 1.04081e-10, -9.31604e-14),
    30: (0.0, 2.00382e-05, -5.78531e-08, 1.07159e-10, -8.91147e-14),
}  # fmt: skip


def rows(d8, d17, d22, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (84.32721, 2.0, 1.8208),  # 1
        (22.4225, 6.533, None),
        (40.43903, 2.0, 1.90043),
        (22.79897, 18.443, None),
        (-36.72174, 2.0, 1.49782),  # 5
        (108.66132, 0.15, None),
        (86.07473, 6.091, 2.001),
        (-113.52466, d8, None),
        (56.20536, 8.334, 1.58313),
        (-34.82724, 1.5, 1.62896),  # 10
        (-62.67282, 0.15, None),
        (1521.9169, 1.5, 1.51742),
        (63.48881, 6.126, None),
        (32.18721, 1.5, 1.83207),
        (23.97842, 11.952, 1.48749),  # 15
        (-42.36534, 1.5, 1.79889),
        (-64.06791, d17, None),
        (INF, 4.0, None),
        (-402.90754, 1.5, 1.744),
        (29.51707, 4.016, 1.80244),  # 20
        (67.51202, 1.0, None),
        (INF, d22, None),
        (30.01453, 8.025, 1.49782),
        (-48.32228, 1.5, 1.88202),
        (-80.74589, 0.15, None),  # 25
        (73.99805, 1.5, 1.90043),
        (19.28578, 8.991, 1.49782),
        (131.61654, d28, None),
        (-135.0, 5.02, 1.7725),
        (-45.9044, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10379319B2/example-4")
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
