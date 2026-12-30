"""Zoom lens, 12 elements, 3.33 to 31.57 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d12, d14, d21, d28
    1: (0.6, 18.77, 8.0, 0.82, 1.18231),
    2: (11.08, 8.28, 6.05, 2.77, 1.2041),
    3: (17.37, 2.0, 6.45, 2.37, 1.20375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.6526, 3.5081e-05, 4.9996e-05, -1.2571e-05, 1.2013e-06, -4.2106e-08),
    13: (0.0, -0.0006113, 3.7626e-05, -3.0371e-06, 8.2534e-08, 4.7303e-09),
    14: (0.0, -0.00063477, 5.2897e-05, -4.8141e-06, 2.1498e-07, 0.0),
    19: (-1.4504, -0.00025282, 2.3578e-06, -8.6965e-08, 1.633e-09, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d21, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (37.768, 1.2, 1.84666),  # 1
        (23.183, 5.4, 1.497),
        (-162.271, 0.2, None),
        (20.034, 2.9, 1.72916),
        (54.755, d5, None),  # 5
        (50.954, 0.5, 1.883),
        (5.771, 3.2, None),
        (-7.52, 0.05, 1.51313),
        (-7.645, 0.75, 1.6968),
        (11.949, 0.1, None),  # 10
        (12.887, 1.6, 1.84666),
        (-21.792, d12, None),
        (29.932, 1.7, 1.68893),
        (-63.977, d14, None),
        (-13.258, 0.86, 1.84666),  # 15
        (25.501, 0.1, None),
        (26.834, 1.8, 1.6968),
        (-14.058, 0.2, None),
        (13.294, 0.05, 1.51313),
        (12.672, 2.75, 1.58313),  # 20
        (-12.672, d21, None),
        (INF, 0.2, 1.5488),
        (INF, 0.75, 1.51633),
        (INF, 0.45, None),
        (INF, 13.3, 1.51633),  # 25
        (INF, 0.45, None),
        (INF, 0.7, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7215485B2/example-3")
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
