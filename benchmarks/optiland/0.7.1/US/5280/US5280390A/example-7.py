"""Zoom lens, 8 elements, 25.82 to 48.7 mm, f/3.9 to 7.3. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (8.5, 8.69528),
    2: (1.973, 36.535811),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 2.1526709e-05, 1.5131036e-07, 2.7716102e-09),
    9: (0.0, 7.3223433e-05, 6.8860501e-07, -7.8205791e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (238.699, 1.7, 1.73077),  # 1
        (10.401, 3.177, None),
        (17.035, 5.1, 1.68893),
        (638.388, 4.466, None),
        (20.575, 3.746, 1.48749),  # 5
        (-9.248, 1.37, 1.84666),
        (-13.285, 2.237, None),
        (-18.548, 1.4, 1.58913),
        (-14.433, d9, None),
        (-18.92, 2.374, 1.80518),  # 10
        (-13.583, 3.826, None),
        (-10.918, 1.35, 1.834),
        (-21.742, 1.101, None),
        (-17.036, 1.4, 1.834),
        (-48.906, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5280390A/example-7")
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
print(json.dumps(out))
