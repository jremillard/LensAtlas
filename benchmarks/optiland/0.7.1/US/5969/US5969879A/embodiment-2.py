"""Zoom lens, 10 elements, 9.99 to 30.01 mm, f/2.67 to 2.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d20
    1: (4.056, 15.578, 8.082, 5.644, 5.0),
    2: (12.052, 7.581, 6.377, 7.326, 5.0),
    3: (15.924, 3.71, 6.534, 7.137, 5.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-7.514932, 2.71327e-05, -1.22756e-06, 6.80569e-08, -1.19203e-09),
}  # fmt: skip


def rows(d5, d10, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (61.244, 1.0, 1.847),  # 1
        (28.436, 5.03, 1.774),
        (409.333, 0.1, None),
        (22.304, 3.48, 1.639),
        (52.809, d5, None),  # 5
        (57.073, 0.8, 1.806),
        (6.846, 4.04, None),
        (-29.875, 0.8, 1.518),
        (8.127, 2.0, 1.847),
        (35.711, d10, None),  # 10
        (INF, 1.0, None),
        (20.212, 2.2, 1.774),
        (-12.433, 0.3, None),
        (-10.753, 0.8, 1.728),
        (-53.237, d15, None),  # 15
        (19.408, 0.8, 1.847),
        (10.033, 2.12, 1.589),
        (-24.725, d18, None),
        (INF, 5.0, 1.517),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969879A/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
