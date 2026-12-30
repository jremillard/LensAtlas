"""Zoom lens for a video camera, 7 elements, 9 to 54 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.45  # no value depends on it

POSITIONS = {  # d3, d5, d7, d14
    1: (2.454, 2.26, 48.186, 13.5909),
    2: (30.162, 8.033, 14.434, 13.591),
    3: (49.345, 2.311, 1.263, 13.5906),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -3.8647e-05, -1.1873e-07, 5.3843e-10),
    12: (0.0, 0.00075376, -2.2689e-05, -1.3258e-06),
    14: (0.0, -0.00026537, 5.5922e-06, 2.9573e-07),
}  # fmt: skip


def rows(d3, d5, d7, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (47.2936, 1.9999, 1.80518),  # 1
        (29.2889, 11.9987, 1.56965),
        (-237.4779, d3, None),
        (-32.5041, 1.3398, 1.883),
        (22.9554, d5, None),  # 5
        (1181.7011, 2.4984, 1.84666),
        (-48.5476, d7, None),
        (INF, 1.7728, None),
        (7.6872, 7.091, 1.7495),
        (-59.3248, 0.9925, None),  # 10
        (-8.3538, 0.3666, 1.84666),
        (6.3068, 1.8108, None),
        (10.6274, 3.1079, 1.60311),
        (-8.0215, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4995707A/embodiment-7")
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
