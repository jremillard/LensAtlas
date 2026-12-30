"""Zoom lens, 11 elements, 5.07 to 17.4 mm, f/3.6 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17
    1: (0.6, 10.22, 6.32, 1.51),
    2: (6.46, 4.36, 4.36, 3.48),
    3: (10.32, 0.5, 2.05, 5.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.96007e-05, 9.20191e-08, -9.46895e-09, -3.43126e-10),
    6: (0.0, -4.66055e-05, 3.45368e-07, -2.10437e-08, -4.7011e-11),
    12: (0.0, -0.000250803, -3.40928e-05, 6.25715e-06, -4.27674e-07),
    13: (0.0, -0.000100039, -2.55299e-05, 5.64606e-06, -4.33993e-07),
    15: (0.0, -0.000348071, -4.8751e-06, 1.54082e-06, -9.8901e-08),
}  # fmt: skip


def rows(d6, d11, d14, d17):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (61.265, 0.8, 2.00069),  # 1
        (10.388, 1.94, None),
        (INF, 8.4, 1.90366),
        (INF, 0.3, None),
        (16.191, 2.55, 1.8208),  # 5
        (-23.992, d6, None),
        (75.7, 0.5, 1.883),
        (7.487, 1.13, None),
        (-18.197, 0.45, 1.883),
        (6.886, 1.22, 1.92286),  # 10
        (76.975, d11, None),
        (9.531, 1.53, 1.6779),
        (-55.362, 1.0, None),
        (INF, d14, None),
        (8.917, 2.75, 1.62299),  # 15
        (-6.211, 0.54, 1.92286),
        (-11.293, d17, None),
        (-22.013, 0.5, 2.0033),
        (4.213, 2.98, 1.64),
        (11.057, 0.9, None),  # 20
        (12.761, 1.88, 1.84666),
        (-47.501, 3.51, None),
        (INF, 0.5, 1.5168),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),  # 25
        (INF, 0.37, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7684122B2/example-4")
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
