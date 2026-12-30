"""Zoom lens, 13 elements, 6.51 to 30.717 mm, f/3.61 to 4.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.33  # no value depends on it

POSITIONS = {  # d10, d15, d21, d28, d32
    1: (1.1995, 12.28609, 8.98739, 2.97987, 0.699706),
    2: (8.2821, 5.20376, 3.72664, 8.24053, 0.699877),
    3: (12.28587, 1.19964, 3.98937, 7.97793, 0.699925),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (2.6749, 2.0272e-05, 1.3958e-07, 1.7694e-11, 8.1589e-12),
    12: (-2.9761, 0.00026998, 0.0, 0.0, 0.0),
    18: (-16.8053, 6.8182e-05, -2.9596e-06, 2.0711e-08, 0.0),
    23: (-62.0236, -0.00082358, 5.9318e-05, -2.5454e-06, 4.5046e-08),
}  # fmt: skip


def rows(d10, d15, d21, d28, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (27.0714, 1.0, 1.84666),  # 1
        (10.8124, 3.1, None),
        (INF, 6.0, 1.804),
        (INF, 0.0, 1.804),
        (INF, 6.0, 1.804),  # 5
        (INF, 0.2, None),
        (88.3161, 2.1, 1.62263),
        (-20.7757, 0.2, None),
        (17.3587, 2.2, 1.49782),
        (-121.58, d10, None),  # 10
        (-21.8799, 0.8, 1.8208),
        (9.5495, 1.1, None),
        (-10.0479, 0.8, 1.754998),
        (11.2226, 1.8, 1.84666),
        (-20.5128, d15, None),  # 15
        (INF, 0.2, None),
        (7.4197, 2.2, 1.62263),
        (-32.4532, 0.2, None),
        (7.3179, 2.3, 1.603001),
        (-8.184, 0.8, 1.882997),  # 20
        (5.5046, d21, None),
        (7.34, 2.7, 1.51633),
        (-19.677, 0.2, None),
        (11.5934, 2.8, 1.49782),
        (-7.3626, 0.8, 1.882997),  # 25
        (7.6006, 0.9, None),
        (8.9259, 1.8, 1.48749),
        (362.069, d28, None),
        (INF, 1.65, 1.54437),
        (INF, 0.5, None),  # 30
        (INF, 0.5, 1.51633),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7515352B2/example-3")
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
