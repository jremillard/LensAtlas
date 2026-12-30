"""Zoom lens, 6 elements, 24.7 to 48.5 mm, f/5.6 to 7.8. Optiland 0.7.1.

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
    1: (7.16, 6.340034),
    2: (3.93, 15.895701),
    3: (1.69, 28.893925),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.031876, -9.8609e-05, 2.7001e-06, -6.1265e-08, 1.6555e-09, -2.9432e-11),
    4: (0.520132, 0.00017694, 2.8158e-06, 4.3221e-08, 9.5704e-09, -7.0674e-10),
    8: (1.3154, 3.935e-05, 2.0192e-06, -4.6044e-08, 4.4281e-10, -2.3673e-13),
    9: (-0.409474, -9.9653e-05, 1.9616e-06, -7.487e-08, 8.766e-10, -6.3598e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-31.119, 0.9, 1.76182),  # 1
        (15.269, 0.15, None),
        (12.051, 3.0, 1.6841),
        (-31.922, 3.3, None),
        (-133.555, 1.0, 1.84666),  # 5
        (16.67, 3.6, 1.72342),
        (-11.346, d7, None),
        (-31.0, 3.1, 1.5247),
        (-21.108, 4.15, None),
        (-8.709, 1.3, 1.8042),  # 10
        (-39.469, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6844987B2/example-3")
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
