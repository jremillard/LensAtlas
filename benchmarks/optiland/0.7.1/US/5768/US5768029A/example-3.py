"""Zoom lens, 11 elements, 25.2 to 100 mm, f/4.54 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d16, d20, d22
    1: (1.2, 25.1511, 4.2768, 1.0, 33.312),
    2: (13.4747, 10.3081, 2.0581, 3.2183, 45.988),
    3: (30.3865, 1.2783, 1.0, 4.2776, 61.636),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, 2.1918e-05, -2.9023e-08, 4.4504e-09, -5.9894e-11, 3.1765e-13),
    19: (0.0, -7.7374e-05, -1.2648e-07, -2.068e-09, 2.311e-11, -1.1142e-13),
}  # fmt: skip


def rows(d3, d9, d16, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (60.6491, 2.0, 1.84666),  # 1
        (40.3467, 4.492, 1.72916),
        (497.0114, d3, None),
        (254.4307, 1.2, 1.7725),
        (18.168, 7.248, None),  # 5
        (-36.0691, 1.2, 1.7725),
        (63.3487, 0.2, None),
        (41.584, 2.734, 1.84666),
        (-120.0723, d9, None),
        (INF, 1.0, None),  # 10
        (24.9215, 2.86, 1.51633),
        (-617.6101, 0.2, None),
        (18.9826, 3.052, 1.48749),
        (93.0258, 3.146, None),
        (-18.9497, 1.2, 1.84666),  # 15
        (-56.1226, d16, None),
        (31.027, 3.756, 1.65844),
        (-29.3251, 2.735, None),
        (-556.015, 1.2, 1.7725),
        (32.938, d20, None),  # 20
        (49.0324, 1.2, 1.51633),
        (37.1931, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5768029A/example-3")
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
