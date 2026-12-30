"""Zoom lens, 14 elements, 6.44 to 62.54 mm, f/3.57 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d18, d25, d28
    1: (0.7, 14.46, 15.68, 4.91, 11.3),
    2: (8.73, 6.42, 6.9, 12.91, 12.01),
    3: (14.66, 0.5, 0.5, 28.34, 3.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -4.38966e-06, -1.91366e-07, 4.81848e-10, -9.54519e-13),
    8: (0.0, 2.29347e-06, -2.49275e-07, 1.26189e-09, -2.67086e-12),
    9: (0.0, 0.000346412, -1.06969e-05, 1.68348e-07, -9.59194e-10),
    10: (0.0, 0.000231436, -1.10427e-05, 1.34542e-07, -5.20044e-10),
    19: (-0.03, -0.000122877, 2.60859e-06, -1.37347e-07, 3.38239e-09),
    20: (0.0, 0.000114647, 3.26236e-06, -1.82366e-07, 4.37908e-09),
    28: (0.0, 0.000241744, 5.4282e-07, 6.7985e-08, -1.94165e-09),
}  # fmt: skip


def rows(d8, d13, d18, d25, d28):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (-65.341, 1.25, 1.92286),  # 1
        (30.656, 1.58, None),
        (INF, 20.0, 1.883),
        (INF, 0.2, None),
        (114.433, 3.17, 1.6968),  # 5
        (-38.49, 0.2, None),
        (23.076, 3.92, 1.6935),
        (-295.72, d8, None),
        (-62.81, 1.0, 1.8061),
        (10.054, 1.37, None),  # 10
        (23.42, 0.81, 1.834),
        (10.758, 2.02, 1.92286),
        (21.953, d13, None),
        (20.606, 1.96, 1.92286),
        (-500.211, 0.5, None),  # 15
        (INF, 2.14, None),
        (-17.992, 0.85, 1.834),
        (128.562, d18, None),
        (11.483, 3.92, 1.497),
        (-15.733, 0.2, None),  # 20
        (30.25, 2.2, 1.497),
        (-39.295, 0.2, None),
        (218.999, 2.91, 1.6968),
        (-10.277, 0.7, 1.801),
        (15.308, d25, None),  # 25
        (-13.028, 0.65, 1.834),
        (39.859, 4.02, 1.58313),
        (-8.547, d28, None),
        (INF, 0.75, 1.51633),
        (INF, 0.5, None),  # 30
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7508593B2/example-6")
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
