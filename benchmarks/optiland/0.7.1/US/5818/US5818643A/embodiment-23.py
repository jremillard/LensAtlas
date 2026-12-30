"""Optical disc objective with movable collimator, 3 elements, NA 0.606. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.65  # um
STOP = 4
EPD = 0.25  # no value depends on it

POSITIONS = {  # d2, d6, d7
    1: (6.59, 2.301, 0.5),
    2: (5.71, 2.296, 0.6),
    3: (4.92, 2.28, 0.7),
    4: (1.37, 2.132, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    5: (-1.08974, 0.00288628, 3.16847e-06, -6.03541e-06, -5.03967e-07, -6.87062e-08, -6.17509e-09, -8.18994e-10, -2.01841e-10),
    6: (-23.5194, -0.000616199, -0.000132179, -2.76214e-05, -2.33274e-06, -1.20936e-07, 4.53476e-08, 1.49463e-08, -1.93636e-09),
}  # fmt: skip


def rows(d2, d6, d7):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (27.0, 2.0, 1.82793),  # 1
        (-85.707, d2, None),
        (-32.5, 1.5, 1.82793),
        (31.124, 5.0, None),
        (2.8, 3.3, 1.49936),  # 5
        (-6.913, d6, None),
        (INF, d7, 1.57747),
        (INF, 0.0, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5818643A/embodiment-23")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
