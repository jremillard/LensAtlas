"""Zoom lens, 7 elements, 6.95 to 19.82 mm, f/2.8 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.35  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (16.0, 5.41, 1.71, 1.458558),
    2: (8.01, 6.92, 5.37, 1.471028),
    3: (1.53, 4.53, 15.52, 1.49756),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000229038, -7.36924e-06, 2.34103e-07, -8.93361e-09),
    6: (0.0, 6.05876e-05, 1.21497e-05, -6.68719e-08, 0.0),
    7: (0.0, 0.000159111, 1.1364e-05, 0.0, 0.0),
    13: (0.0, -0.000272178, 1.70604e-05, -8.01931e-07, 1.40239e-08),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (71.517, 1.5, 1.8061),  # 1
        (6.546, 2.39, None),
        (10.472, 1.61, 1.92286),
        (17.375, d4, None),
        (INF, 0.8, None),  # 5
        (11.023, 1.73, 1.583126),
        (-19.937, 0.23, None),
        (5.608, 2.45, 1.643507),
        (-17.615, 0.91, 1.84666),
        (4.458, d10, None),  # 10
        (18.804, 1.49, 1.527082),
        (-96.678, d12, None),
        (17.357, 1.66, 1.72727),
        (94.511, 0.75, None),
        (INF, 3.42, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6888683B2/example-10")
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
