"""Zoom lens, 13 elements, 29 to 101.29 mm, f/3.6 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25
    1: (1.94, 10.78, 7.64, 39.487977),
    2: (13.38, 5.84, 4.36, 52.274222),
    3: (29.12, 1.14, 2.25, 65.324406),
}

ASPHERES = {  # surface: K, A4, A6, A8
    23: (-1.0, -5.796e-05, -9.589e-08, -5.673e-10),
}  # fmt: skip


def rows(d5, d13, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (180.202, 1.8, 1.84666),  # 1
        (69.824, 6.91, 1.60311),
        (-238.042, 0.1, None),
        (37.783, 4.81, 1.6968),
        (69.749, d5, None),  # 5
        (74.32, 1.5, 1.83481),
        (13.351, 5.04, None),
        (-26.04, 1.3, 1.804),
        (128.299, 0.1, None),
        (31.61, 4.2, 1.84666),  # 10
        (-31.61, 0.49, None),
        (-23.568, 1.3, 1.804),
        (886.0, d13, None),
        (INF, 1.0, None),
        (32.4, 3.94, 1.6968),  # 15
        (-42.907, 0.1, None),
        (27.56, 3.9, 1.48749),
        (-82.03, 1.07, None),
        (-26.589, 1.5, 1.84666),
        (4861.178, d20, None),  # 20
        (53.834, 4.09, 1.58913),
        (-23.825, 1.66, None),
        (-303.03, 0.3, 1.527),
        (-76.269, 2.0, 1.7725),
        (47.073, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6487023B2/embodiment-3")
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
