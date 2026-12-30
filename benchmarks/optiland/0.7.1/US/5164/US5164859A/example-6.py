"""Zoom lens, 9 elements, 28.92 to 68 mm, f/3.5 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (9.04, 8.51),
    2: (3.5, 29.9),
    3: (1.49, 48.17),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 4.3771496e-05, 3.3409765e-09, 6.151735e-09),
    10: (0.0, -3.6242524e-05, -2.8552038e-07, 3.8808464e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (1000.0, 1.2, 1.73077),  # 1
        (25.825, 4.11, None),
        (-14.363, 1.1, 1.83481),
        (-27.711, 0.2, None),
        (34.987, 6.7, 1.72047),  # 5
        (-30.577, 1.16, None),
        (23.491, 4.02, 1.48749),
        (-11.372, 1.3, 1.80518),
        (-20.576, 2.03, None),
        (-41.988, 1.35, 1.49176),  # 10
        (-21.682, d11, None),
        (-31.728, 2.69, 1.80518),
        (-15.809, 1.47, None),
        (-19.145, 1.35, 1.834),
        (-49.397, 3.48, None),  # 15
        (-11.168, 1.4, 1.79952),
        (-42.43, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5164859A/example-6")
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
