"""Zoom lens, 12 elements, 18.5 to 33.99 mm, f/4.3 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d8, d11, d24
    1: (18.4, 8.41, 37.012859),
    2: (9.27, 5.14, 45.191434),
    3: (1.4, 1.4, 58.769782),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, -3.7647e-05, -2.7292e-08, -1.1154e-10),
}  # fmt: skip


def rows(d8, d11, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (42.781, 1.5, 1.7725),  # 1
        (15.57, 9.25, None),
        (113.619, 1.5, 1.804),
        (23.859, 2.55, None),
        (32.745, 2.2, 1.52538),  # 5
        (22.632, 2.95, None),
        (86.327, 3.8, 1.78472),
        (-85.217, d8, None),
        (24.077, 3.87, 1.53172),
        (-25.767, 1.5, 1.834),  # 10
        (-545.179, d11, None),
        (INF, 1.7, None),
        (59.104, 2.49, 1.51742),
        (-32.967, 0.1, None),
        (30.948, 2.16, 1.51742),  # 15
        (265.45, 1.04, None),
        (-29.872, 1.5, 1.744),
        (-120.776, 8.22, None),
        (479.675, 1.5, 1.84666),
        (27.054, 1.67, None),  # 20
        (-229.357, 3.04, 1.51633),
        (-25.994, 0.1, None),
        (164.353, 3.0, 1.51633),
        (-48.886, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853497B2/embodiment-2")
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
