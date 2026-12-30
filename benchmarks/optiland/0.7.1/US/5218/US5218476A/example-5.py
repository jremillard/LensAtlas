"""Zoom lens, 12 elements, 28.9 to 78.07 mm, f/4 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d22
    1: (3.1, 9.9, 8.51),
    2: (7.58, 4.9, 26.02),
    3: (11.52, 2.27, 47.86),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -3.0610322e-05, 1.730828e-08, 1.781947e-09),
    16: (0.0, 4.0322927e-05, 1.458405e-07, 7.6957961e-10),
}  # fmt: skip


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-67.0, 1.5, 1.834),  # 1
        (30.001, 0.68, None),
        (30.169, 5.94, 1.6968),
        (-43.983, 0.1, None),
        (77.305, 2.27, 1.6968),  # 5
        (-931.231, d6, None),
        (-22.586, 1.2, 1.83481),
        (10.127, 4.08, 1.80518),
        (231.014, 1.87, None),
        (-34.701, 1.4, 1.49176),  # 10
        (-28.642, 0.58, None),
        (16.699, 6.7, 1.48749),
        (-10.395, 1.8, 1.80518),
        (-26.607, 0.09, None),
        (1036.687, 2.4, 1.58913),  # 15
        (-16.961, d16, None),
        (207.307, 3.1, 1.80518),
        (-22.394, 0.48, None),
        (-38.014, 1.3, 1.834),
        (44.888, 4.5, None),  # 20
        (-10.31, 1.4, 1.7725),
        (-49.443, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5218476A/example-5")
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
