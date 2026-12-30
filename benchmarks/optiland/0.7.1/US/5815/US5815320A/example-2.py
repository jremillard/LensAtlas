"""Zoom lens, 10 elements, 39.14 to 106.8 mm, f/4.04 to 8.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d20
    1: (1.44, 3.73, 14.53, 6.77964),
    2: (9.27, 6.04, 4.12, 35.56467),
    3: (12.35, 6.03, 1.12, 53.7251),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 3.77729e-05, 2.37906e-07, -3.05853e-09),
}  # fmt: skip


def rows(d4, d7, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-35.955, 1.2, 1.80518),  # 1
        (-90.693, 0.15, None),
        (34.373, 2.52, 1.713),
        (-92.665, d4, None),
        (-23.875, 1.2, 1.51633),  # 5
        (-21.873, 0.53, None),
        (INF, d7, None),
        (-16.81, 0.8, 1.58913),
        (27.36, 0.81, None),
        (19.858, 2.24, 1.80518),  # 10
        (498.43, 1.8, None),
        (25.311, 1.0, 1.84666),
        (10.594, 5.2, 1.58313),
        (-20.834, d14, None),
        (-24.241, 2.8, 1.84666),  # 15
        (-17.975, 0.28, None),
        (-22.927, 1.3, 1.6968),
        (-124.98, 3.26, None),
        (-22.468, 1.5, 1.6968),
        (-122.192, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815320A/example-2")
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
