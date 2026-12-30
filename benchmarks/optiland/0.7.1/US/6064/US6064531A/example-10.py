"""Zoom lens, 7 elements, 25.6 to 72.7 mm, f/4.63 to 11.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (2.1, 10.011, 5.400271),
    2: (12.264, 1.0, 46.407154),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.21945, 0.000207987, -3.80627e-06, 1.80825e-07, -3.20556e-09),
    13: (1.12658, -5.88716e-05, 1.15526e-06, -1.46559e-08, 1.33748e-10),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (11.72, 1.8, 1.762),  # 1
        (19.45, 1.768, None),
        (59.523, 1.0, 1.84666),
        (23.164, d4, None),
        (INF, 0.75, None),  # 5
        (-8.183, 1.279, 1.57501),
        (-16.126, 0.166, None),
        (108.336, 1.687, 1.60311),
        (-28.293, 0.2, None),
        (54.397, 2.6, 1.51633),  # 10
        (-11.5, d11, None),
        (-19.413, 2.2, 1.72151),
        (-15.735, 0.625, None),
        (-12.296, 1.5, 1.6968),
        (212.414, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6064531A/example-10")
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
