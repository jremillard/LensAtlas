"""Zoom lens, 5 elements, 38.8186 to 97.9851 mm, f/4 to 10. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11
    1: (14.6093, 9.5284),
    2: (7.2634, 33.4025),
    3: (2.9973, 68.3999),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -9.79345e-05, -4.46452e-07, -1.0552e-08, 4.99894e-11),
    8: (0.0, 4.80795e-05, 2.12523e-07, 1.62692e-09, -1.53185e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-20.1829, 1.88, 1.86074),  # 1
        (-22.4096, 0.13, None),
        (29.9601, 2.26, 1.58518),
        (20.3638, 4.4, None),
        (90.0185, 5.03, 1.48749),  # 5
        (-12.5711, 0.5, None),
        (INF, d7, None),
        (-36.6064, 3.02, 1.58518),
        (-29.0312, 5.78, None),
        (-11.4707, 1.81, 1.78797),  # 10
        (-30.6941, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5796527A/embodiment-3")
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
