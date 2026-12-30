"""Zoom lens, 7 elements, 8.12 to 22.94 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d11, d13, d17
    1: (14.982, 7.397, 4.518, 0.636287),
    2: (6.156, 13.467, 4.024, 0.606518),
    3: (1.6, 23.697, 1.69, 0.509503),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00021546, -3.7573e-06, -3.4241e-09, -3.1421e-09),
    6: (0.0, -0.00038548, -3.4542e-06, -1.3573e-07, -9.1906e-11),
    12: (0.0, 6.8682e-05, 1.8063e-06, -5.0041e-07, -7.4438e-10),
    13: (0.0, 7.5954e-05, 2.0008e-06, -6.9394e-07, 4.3396e-09),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (52.794, 0.95, 1.816),  # 1
        (6.764, 2.4, None),
        (10.97, 1.76, 1.84666),
        (23.614, d4, None),
        (INF, 0.5, None),  # 5
        (7.702, 1.5, 1.6935),
        (-200.0, 0.55, 1.60342),
        (5.275, 2.2, 1.72916),
        (-37.04, 0.2, None),
        (9.27, 0.6, 1.71736),  # 10
        (4.352, d11, None),
        (26.04, 1.55, 1.6935),
        (-47.694, d13, None),
        (INF, 0.4, 1.5488),
        (INF, 0.39, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7215484B2/embodiment-3")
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
