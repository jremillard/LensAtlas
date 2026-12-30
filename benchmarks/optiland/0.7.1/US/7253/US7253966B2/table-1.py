"""Zoom lens, 9 elements, 18.50 to 53.30 mm, f/3.5 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.93  # no value depends on it

POSITIONS = {  # d10, d19
    1: (38.23, 37.424438),
    2: (2.03, 74.179802),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -2.7724e-05, -4.0939e-09, -8.4597e-10, 4.8128e-12, -1.3019e-14),
}  # fmt: skip


def rows(d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (509.738, 3.06, 1.62004),  # 1
        (-509.738, 0.1, None),
        (47.626, 1.2, 1.713),
        (16.299, 7.36, None),
        (57.087, 1.0, 1.6968),  # 5
        (18.5, 3.63, None),
        (39.626, 4.04, 1.69895),
        (-497.937, 0.2, None),
        (71.551, 1.9, 1.52538),
        (58.318, d10, None),  # 10
        (INF, 0.6, None),
        (36.551, 2.15, 1.58913),
        (-167.832, 0.1, None),
        (22.262, 6.27, 1.51633),
        (-238.944, 1.78, None),  # 15
        (-38.429, 6.0, 1.6727),
        (18.321, 0.8, None),
        (36.503, 5.3, 1.51742),
        (-21.62, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7253966B2/table-1")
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
