"""Zoom lens, 7 elements, 36.16 to 107.97 mm, f/3.8 to 11.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (17.0, 3.920432),
    2: (8.31, 29.596183),
    3: (4.53, 63.030168),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (7.5594, -0.00010371, -7.877e-07, 1.1867e-08, -2.4625e-10, 0.0),
    9: (8.3393, 6.1247e-05, 4.2495e-08, -2.4386e-10, 1.1753e-10, -7.7475e-13),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-22.77, 1.1, 1.7408),  # 1
        (-37.64, 1.1, None),
        (110.92, 2.05, 1.5254),
        (229.11, 4.0, None),
        (62.19, 0.79, 1.834),  # 5
        (27.86, 3.45, 1.5182),
        (-13.43, 1.0, None),
        (INF, d8, None),
        (-32.02, 2.35, 1.5254),
        (-28.02, 4.28, None),  # 10
        (-26.05, 1.31, 1.5163),
        (-37.64, 3.75, None),
        (-14.5, 1.62, 1.7292),
        (-61.14, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6459536B2/example-5")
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
