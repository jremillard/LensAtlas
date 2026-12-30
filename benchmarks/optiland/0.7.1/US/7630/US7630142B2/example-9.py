"""Zoom lens, 13 elements, 5.93 to 57.17 mm, f/3.29 to 5.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d14, d19, d22, d24
    1: (0.53, 15.11, 8.16, 0.71, 4.36, 8.85),
    2: (10.81, 4.51, 1.5, 4.07, 4.96, 11.58),
    3: (18.72, 0.49, 1.0, 8.96, 10.54, 1.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -5.42983e-06, 1.38492e-08, -1.14651e-10, -1.8423e-11),
    5: (0.0, 4.7265e-06, 8.65089e-08, -2.41488e-09, -1.57422e-12),
    7: (0.0, -0.000292122, 4.31976e-06, -2.28965e-07, 3.36891e-10),
    15: (0.597, -0.000190173, 1.68973e-06, -4.82919e-08, -2.13859e-11),
    16: (0.0, 9.02659e-05, 2.98286e-06, -7.15741e-08, 4.04396e-10),
    24: (0.0, 0.000114189, -4.67268e-06, 1.49193e-07, -1.97043e-09),
}  # fmt: skip


def rows(d5, d10, d14, d19, d22, d24):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (633.665, 1.22, 1.84666),  # 1
        (50.904, 2.71, 1.48749),
        (-97.884, 0.15, None),
        (20.036, 3.27, 1.58913),
        (-424.57, d5, None),  # 5
        (-154.607, 0.85, 1.7432),
        (7.037, 3.13, None),
        (-13.249, 0.65, 1.72916),
        (-400.246, 1.44, 1.92286),
        (-31.893, d10, None),  # 10
        (INF, 0.99, None),
        (-2601.62, 1.14, 1.90366),
        (-48.956, 11.0, None),
        (INF, d14, None),
        (11.696, 4.3, 1.497),  # 15
        (-13.542, 0.15, None),
        (-186.492, 0.75, 1.883),
        (18.191, 1.76, 1.6727),
        (88.947, d19, None),
        (13.139, 3.44, 1.497),  # 20
        (-22.439, 0.7, 1.90366),
        (12.447, d22, None),
        (37.219, 2.4, 1.58913),
        (-15.857, d24, None),
        (INF, 0.85, 1.54771),  # 25
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630142B2/example-9")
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
