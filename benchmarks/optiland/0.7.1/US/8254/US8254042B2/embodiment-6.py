"""Zoom lens with dome replacement lens of glass, 12 elements, 3.42 to 123 mm, f/1.65 to 4.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.17  # no value depends on it

POSITIONS = {  # d9, d14, d17, d22, d27
    1: (0.53, 26.24, 12.25, 11.73, 0.994697),
    2: (20.67, 6.1, 8.08, 15.9, 0.986472),
    3: (25.82, 0.94, 20.78, 3.2, 1.003606),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-0.8615, -0.000166, 0.0, 0.0, 0.0),
    17: (-72470.0, -0.0001476, 8.375e-07, 0.0, 0.0),
    18: (-1.725, -1.778e-05, 9.327e-08, 6.544e-10, -1.978e-11),
    19: (15.6, 6.979e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d14, d17, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (67.5, 2.0, 1.51633),  # 1
        (65.5, 2.5, None),
        (93.082, 1.7, 1.84666),
        (37.754, 5.01, 1.51633),
        (-1064.85, 0.2, None),  # 5
        (39.488, 3.58, 1.51633),
        (477.037, 0.2, None),
        (25.639, 2.83, 1.6968),
        (56.001, d9, None),
        (50.079, 0.7, 2.0006),  # 10
        (5.922, 3.46, None),
        (-19.963, 0.6, 1.62299),
        (7.191, 2.8, 1.92286),
        (43.93, d14, None),
        (INF, 1.07, None),  # 15
        (51.417, 2.7, 1.58313),
        (-878.094, d17, None),
        (15.349, 2.82, 1.58313),
        (-48.1, 0.33, None),
        (238.502, 0.6, 1.84666),  # 20
        (14.264, 3.52, 1.60311),
        (-17.953, d22, None),
        (INF, 1.5, None),
        (INF, 1.1, 1.544),
        (INF, 0.4, None),  # 25
        (INF, 0.7, 1.49),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8254042B2/embodiment-6")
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
