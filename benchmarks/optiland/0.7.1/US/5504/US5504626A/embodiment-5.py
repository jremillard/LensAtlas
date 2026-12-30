"""Zoom lens, 11 elements, 29 to 106.1 mm, f/4.6 to 5.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d13, d17, d21
    1: (30.011, 18.507, 2.8, 17.291, 39.358324),
    2: (6.248, 10.855, 6.159, 9.692, 60.192065),
    3: (1.3, 1.445, 11.997, 1.8, 92.268901),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (0.0, 1.9283e-05, 1.244e-08, 5.6478e-10, -3.643e-12, 3.7243e-15),
}  # fmt: skip


def rows(d6, d8, d13, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (134.7242, 2.2, 1.7432),  # 1
        (27.0438, 7.095, None),
        (-396.51, 1.9, 1.757),
        (47.8515, 0.15, None),
        (36.7245, 4.5, 1.84666),  # 5
        (124.1468, d6, None),
        (70.6094, 2.0, 1.48749),
        (42.979, d8, None),
        (44.5625, 1.5, 1.84666),
        (21.8587, 6.5, 1.713),  # 10
        (-92.4738, 0.15, None),
        (24.7297, 4.85, 1.48749),
        (INF, d13, None),
        (INF, 1.0, None),
        (-99.3764, 3.5, 1.80518),  # 15
        (-18.1253, 1.4, 1.762),
        (41.0559, d17, None),
        (80.3935, 4.0, 1.53996),
        (-39.4301, 0.15, None),
        (-91.1226, 1.6, 1.80518),  # 20
        (209.5212, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5504626A/embodiment-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
