"""Zoom lens, 11 elements, 1 to 14.88 mm, f/1.85 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d17, d24
    1: (0.17, 5.37, 2.54, 0.947024),
    2: (3.76, 0.76, 1.31, 3.199557),
    3: (5.3, 0.25, 2.2, 1.279197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (8.59691e-09, -0.0029985, -0.000131562, -6.55204e-05, 3.93268e-05),
}  # fmt: skip


def rows(d6, d12, d17, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (14.039, 0.26, 1.84666),  # 1
        (6.203, 0.31, None),
        (10.67, 0.72, 1.6968),
        (-193.059, 0.04, None),
        (5.18, 1.02, 1.6968),  # 5
        (138.84, d6, None),
        (14.953, 0.17, 1.7725),
        (1.554, 0.76, None),
        (-3.46, 0.15, 1.6968),
        (2.264, 0.22, None),  # 10
        (2.672, 0.52, 1.84666),
        (13.95, d12, None),
        (INF, 0.33, None),
        (5.361, 0.76, 1.58313),
        (-3.035, 0.03, None),  # 15
        (-2.81, 0.22, 1.60342),
        (-5.676, d17, None),
        (3.741, 0.17, 1.84666),
        (1.961, 0.74, 1.51823),
        (-6.84, 0.22, None),  # 20
        (25.641, 0.41, 1.51823),
        (-10.398, 1.09, None),
        (INF, 1.09, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754346A/example-3")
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
