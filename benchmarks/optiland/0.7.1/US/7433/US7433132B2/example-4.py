"""Zoom lens, 8 elements, 6.88 to 46.28 mm, f/3.3 to 5.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d7, d15, d17
    1: (0.86, 12.34, 2.15, 5.07),
    2: (7.53, 6.75, 8.73, 3.69),
    3: (13.7, 0.63, 15.24, 1.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.03379e-05, -5.30314e-08, 2.38853e-10, 0.0),
    4: (0.089, -4.93344e-05, 1.67517e-05, -1.98391e-07, 0.0),
    5: (-0.406, -0.000416293, 9.24712e-06, 4.77141e-07, 0.0),
    10: (-0.227, -0.000815716, -2.26164e-05, 0.0, 0.0),
    11: (0.0, 0.000646494, -3.54167e-05, 1.87547e-06, 0.0),
    16: (0.0, 0.000261106, -1.49917e-06, 6.34056e-07, -2e-08),
}  # fmt: skip


def rows(d3, d7, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (20.479, 0.8, 2.0017),  # 1
        (16.826, 4.06, 1.497),
        (-32.919, d3, None),
        (-11.994, 0.91, 1.83481),
        (6.532, 0.78, None),  # 5
        (8.849, 1.86, 1.92286),
        (21.254, d7, None),
        (INF, 0.98, None),
        (INF, -0.1, None),
        (5.038, 3.14, 1.497),  # 10
        (-11.062, 0.29, None),
        (5.13, 1.25, 1.60342),
        (8.213, 0.39, 2.0033),
        (3.497, 0.7, None),
        (INF, d15, None),  # 15
        (22.108, 1.98, 1.7433),
        (-144.779, d17, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.37, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7433132B2/example-4")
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
