"""Zoom projection lens, 15 elements, 15.9 to 30.69 mm, f/2.29 to 3.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d13, d27, d29
    1: (7.13, 24.32, 34.0, 0.4819028),
    2: (4.96, 10.92, 43.82, 0.4782568),
    3: (3.82, 0.8, 57.57, 0.4682579),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-6.26102, 4.19912e-05, -7.35083e-08, 1.1376e-09, -6.73385e-12, 2.35384e-14),
}  # fmt: skip


def rows(d9, d13, d27, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (55.024, 2.0, 1.80139),  # 1
        (16.024, 5.53, None),
        (-31.419, 1.0, 2.0816),
        (25.661, 6.28, 1.71736),
        (-17.351, 1.03, None),  # 5
        (-14.953, 1.4, 1.8042),
        (-45.146, 0.2, None),
        (174.794, 2.99, 1.7495),
        (-39.411, d9, None),
        (-15.385, 1.4, 1.497),  # 10
        (-23.499, 0.21, None),
        (1139.343, 2.23, 1.54814),
        (-63.765, d13, None),
        (INF, 3.78, 1.5924),
        (-34.967, 0.2, None),  # 15
        (35.019, 6.09, 1.497),
        (-26.522, 1.42, 1.7859),
        (-106.294, 3.5, None),
        (-35.577, 1.41, 1.8042),
        (-74.957, 7.95, None),  # 20
        (-117.841, 3.01, 1.68893),
        (-31.772, 4.65, None),
        (94.69, 1.67, 2.0816),
        (20.469, 5.25, 1.497),
        (-82.001, 0.2, None),  # 25
        (64.86, 2.27, 1.72342),
        (INF, d27, None),
        (INF, 3.0, 1.48745),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7548379B2/table-5")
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
