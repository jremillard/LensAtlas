"""Zoom lens, 13 elements, 15.5 to 27.3 mm, f/2.9 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.77  # no value depends on it

POSITIONS = {  # d6, d11, d14, d23
    1: (24.149, 3.125, 8.122, 37.773),
    2: (6.722, 8.179, 3.068, 46.9625),
    3: (3.46, 10.087, 1.16, 50.432),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.49, -4.987e-07, 7.015e-09, -2.808e-11, 5.38e-14),
}  # fmt: skip


def rows(d6, d11, d14, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (44.913, 2.5, 1.78797),  # 1
        (15.754, 14.5, None),
        (-328.018, 2.0, 1.80218),
        (34.778, 4.5, None),
        (36.438, 5.0, 1.7495),  # 5
        (174.054, d6, None),
        (30.163, 1.2, 1.80384),
        (18.063, 5.2, 1.4645),
        (-62.648, 1.407, None),
        (53.843, 5.0, 1.72),  # 10
        (-2680.597, d11, None),
        (-43.632, 1.5, 1.713),
        (13.83, 3.0, 1.72825),
        (93.325, d14, None),
        (34.869, 4.5, 1.50137),  # 15
        (-61.169, 0.5, None),
        (226.288, 2.0, 1.79504),
        (31.935, 2.5, None),
        (-495.542, 3.0, 1.59319),
        (-39.358, 0.2, None),  # 20
        (122.675, 8.3, 1.603),
        (-17.202, 1.8, 1.86074),
        (-33.645, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5321553A/embodiment-5")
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
