"""Zoom lens, 6 elements, 6.795 to 19.666 mm, f/3.43 to 5.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (14.53, 1.97, 5.8),
    2: (6.17, 2.41, 8.08),
    3: (1.12, 3.21, 11.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.000290406, -2.19067e-05, 1.93834e-06, -3.55926e-08),
    4: (0.0, -0.000625636, -1.55735e-05, 1.40541e-06, -3.74784e-08),
    6: (0.0, -0.000384634, -1.86499e-05, 9.9723e-06, -5.98509e-07),
    9: (0.0, 0.00329823, 0.000217032, -1.07505e-05, 8.77866e-06),
    10: (0.0, 0.000919324, -0.000715668, 0.000238646, -2.14848e-05),
    11: (0.0, 0.00104459, -0.000599256, 0.000245269, -2.50329e-05),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (51.789, 0.7, 1.883),  # 1
        (5.837, 1.71, None),
        (13.554, 1.47, 1.82114),
        (75.183, d4, None),
        (INF, -0.72, None),  # 5
        (3.826, 3.0, 1.497),
        (-19.669, 0.5, 1.92286),
        (-133.221, 1.09, 1.6935),
        (-23.946, d9, None),
        (-68.471, 0.8, 1.52542),  # 10
        (7.284, d11, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.05, 1.51633),
        (INF, 0.41, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471459B2/example-1")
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
