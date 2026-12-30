"""Zoom lens for a video camera, 10 elements, 1 to 9.69 mm, f/1.66 to 2.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d15, d18, d22
    1: (0.12, 1.45, 0.3, 1.09, 1.19, 0.2198),
    2: (1.21, 0.53, 0.72, 0.74, 1.55, 0.2116),
    3: (2.82, 0.15, 0.17, 1.36, 0.93, 0.197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-1.63873, 0.0180363, 0.0110421, 0.0050564, 0.00354063, 0.0),
    13: (-8.38054, 0.00386287, 0.017956, 0.0125788, -0.00148101, 0.0),
    16: (-9.78315, 0.0345232, -0.0308742, 0.0243287, -0.0668163, 0.0581092),
}  # fmt: skip


def rows(d5, d10, d11, d15, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (7.738, 0.19, 1.84666),  # 1
        (3.634, 0.87, 1.696797),
        (-33.635, 0.04, None),
        (3.274, 0.56, 1.696797),
        (7.781, d5, None),  # 5
        (6.963, 0.12, 1.882997),
        (0.82, 0.42, None),
        (-1.206, 0.17, 1.583126),
        (1.206, 0.35, 1.84666),
        (18.707, d10, None),  # 10
        (INF, d11, None),
        (1.31, 0.82, 1.583126),
        (-3.84, 0.04, None),
        (1.998, 0.13, 1.92286),
        (1.311, d15, None),  # 15
        (2.607, 0.56, 1.583126),
        (-1.887, 0.12, 1.92286),
        (-2.869, d18, None),
        (INF, 0.38, 1.5168),
        (INF, 0.15, 1.55232),  # 20
        (INF, 0.18, 1.55671),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6587280B2/example-5")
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
