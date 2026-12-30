"""Zoom lens, 10 elements, 36.27 to 68.09 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20
    1: (1.8, 14.84, 3.33, 22.278618),
    2: (7.61, 9.34, 1.0, 24.626273),
    3: (15.48, 1.2, 1.0, 24.621983),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -1.7903e-05, -2.2687e-07, 5.2715e-09),
}  # fmt: skip


def rows(d5, d11, d12, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (32.635, 1.5, 1.80518),  # 1
        (22.604, 6.28, 1.56384),
        (57.485, 0.15, None),
        (26.769, 3.13, 1.5725),
        (45.93, d5, None),  # 5
        (229.8, 1.22, 1.72916),
        (15.86, 2.57, None),
        (36.565, 1.04, 1.7725),
        (17.402, 2.01, None),
        (17.355, 3.04, 1.72825),  # 10
        (39.915, d11, None),
        (INF, d12, None),
        (11.096, 4.23, 1.51633),
        (-17.848, 0.46, None),
        (-14.841, 1.0, 1.78472),  # 15
        (-30.563, 5.98, None),
        (-69.613, 1.87, 1.54814),
        (-22.552, 4.03, None),
        (-7.63, 1.17, 1.7725),
        (-15.576, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311361A/example-5")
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
