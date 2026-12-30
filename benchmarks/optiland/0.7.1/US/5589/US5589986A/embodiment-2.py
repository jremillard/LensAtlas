"""Zoom lens, 9 elements, 6.5 to 65 mm, f/1.8 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d22
    1: (0.8, 25.0843, 5.4351, 8.3977, 1.41),
    2: (15.667, 10.2173, 4.3349, 9.4979, 1.41),
    3: (24.3843, 1.5, 12.3328, 1.5, 1.41),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.00020964, 1.2792e-06, -1.2548e-07),
    12: (0.0, -0.00012908, -3.612e-07, 2.0024e-11),
    16: (0.0, -6.4105e-05, 7.8659e-07, 1.4537e-10),
}  # fmt: skip


def rows(d5, d10, d15, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (41.6441, 1.1, 1.80518),  # 1
        (23.3305, 4.2, 1.60311),
        (285.2795, 0.15, None),
        (23.0527, 2.7, 1.6968),
        (53.5371, d5, None),  # 5
        (91.274, 0.7, 1.7725),
        (5.8578, 3.47, None),
        (-28.3074, 0.7, 1.54771),
        (123.6749, 2.8, 1.84666),
        (-26.6866, d10, None),  # 10
        (INF, 1.5, None),
        (15.3174, 3.4, 1.6779),
        (-21.0759, 0.8, None),
        (-178.8163, 0.7, 1.84666),
        (16.9823, d15, None),  # 15
        (23.4535, 3.5, 1.58913),
        (-17.9681, d17, None),
        (INF, 3.7, 1.59771),
        (INF, 1.6, 1.5242),
        (INF, 1.0, None),  # 20
        (INF, 0.75, 1.48749),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5589986A/embodiment-2")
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
