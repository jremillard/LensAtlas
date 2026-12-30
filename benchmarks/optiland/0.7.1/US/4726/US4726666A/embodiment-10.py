"""Zoom lens for a 35 mm camera, 8 elements, 36.21 to 68.3 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (32.0, 37.64),
    2: (13.8, 45.41),
    3: (0.8, 55.89),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    15: (-2.70009, -6.89073e-07, -7.56256e-07, -1.64291e-07, -2.92319e-08, -4.19946e-09, -4.89686e-10, -4.41276e-11, -2.14513e-12, 2.53048e-13),
    16: (0.647182, 1.10009e-05, 3.10228e-08, -1.88608e-07, -3.49242e-08, -4.39969e-09, -4.18323e-10, -3.0436e-11, -7.3442e-13, 3.1459e-13),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (103.436, 1.4, 1.72),  # 1
        (27.458, 2.4, None),
        (41.297, 1.4, 1.7725),
        (28.486, 5.0, None),
        (28.107, 3.8, 1.7847),  # 5
        (44.853, d6, None),
        (21.42, 4.0, 1.60311),
        (271.015, 2.6, None),
        (18.748, 3.6, 1.60311),
        (52.026, 0.7, None),  # 10
        (200.265, 5.5, 1.80518),
        (15.626, 2.8, None),
        (-25.19, 1.5, 1.7725),
        (-27.423, 0.5, None),
        (25.729, 2.0, 1.6727),  # 15
        (84.088, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726666A/embodiment-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
