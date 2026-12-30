"""Zoom lens, 6 elements, 28.8 to 50 mm, f/4.5 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (9.7, 9.96),
    2: (5.49, 22.51),
    3: (3.31, 33.78),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00016196547, 3.3966042e-06, -1.7979629e-08),
    4: (0.0, 5.5028021e-05, 4.2858951e-06, -9.413347e-09),
    8: (0.0, 1.619338e-05, -3.1705545e-07, 6.5675921e-09),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (112.851, 1.25, 1.51633),  # 1
        (28.043, 2.45, None),
        (-21.667, 4.35, 1.49186),
        (-23.688, 3.77, None),
        (31.551, 3.25, 1.49831),  # 5
        (-8.0, 1.3, 1.80518),
        (-10.707, d7, None),
        (-19.0, 2.19, 1.58547),
        (-13.771, 5.28, None),
        (-9.974, 1.4, 1.717),  # 10
        (-65.191, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5162947A/example-2")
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
