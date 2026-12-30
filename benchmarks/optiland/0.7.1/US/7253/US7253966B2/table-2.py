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
    1: (38.83, 37.652297),
    2: (2.0, 74.387632),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -2.0822e-05, 1.9203e-08, -9.4078e-10, 5.60152e-12, -1.3718e-14),
}  # fmt: skip


def rows(d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (444.292, 3.06, 1.69895),  # 1
        (-444.292, 0.1, None),
        (42.708, 1.2, 1.804),
        (15.736, 8.17, None),
        (3776.523, 1.0, 1.6968),  # 5
        (22.22, 1.84, None),
        (31.745, 5.22, 1.6668),
        (-140.405, 0.2, None),
        (64.463, 1.9, 1.52538),
        (62.546, d10, None),  # 10
        (INF, 0.6, None),
        (54.135, 2.49, 1.58913),
        (-87.008, 0.1, None),
        (18.098, 3.4, 1.51633),
        (304.893, 3.19, None),  # 15
        (-48.503, 5.9, 1.6727),
        (17.164, 1.15, None),
        (37.978, 5.3, 1.51742),
        (-22.94, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7253966B2/table-2")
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
