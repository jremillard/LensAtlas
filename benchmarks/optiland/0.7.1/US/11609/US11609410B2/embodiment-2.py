"""Camera lens, 11 elements, 33.75 to 33.64 mm, f/1.72 to 1.72. Optiland 0.7.1.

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

POSITIONS = {  # d10, d13, d21
    1: (11.29, 10.94, 39.13794),
    2: (10.64, 11.74, 38.989505),
    3: (11.6, 10.56, 39.207707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (3.09216, 1.76602e-05, 8.65801e-09, 1.34333e-11, -5.69195e-14),
}  # fmt: skip


def rows(d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (109.427, 2.48, 1.58313),  # 1
        (33.109, 11.02, None),
        (-280.87, 1.98, 1.58313),
        (53.587, 10.14, None),
        (67.837, 6.0, 1.72916),  # 5
        (-223.991, 0.99, None),
        (60.882, 4.04, 1.713),
        (1617.573, 0.2, None),
        (69.321, 2.5, 1.51633),
        (37.128, d10, None),  # 10
        (41.884, 7.14, 1.83481),
        (-52.238, 1.5, 1.6398),
        (38.909, d13, None),
        (INF, 7.02, None),
        (-18.564, 1.6, 1.80518),  # 15
        (664.345, 3.79, 1.83481),
        (-47.124, 0.46, None),
        (-450.032, 6.07, 1.7725),
        (-26.878, 0.44, None),
        (-49.113, 4.18, 1.7725),  # 20
        (-31.938, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11609410B2/embodiment-2")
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
