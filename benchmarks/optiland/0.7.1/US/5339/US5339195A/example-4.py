"""Zoom lens, 9 elements, 36 to 68 mm, f/4.41 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18
    1: (11.429, 23.410002),
    2: (5.97, 32.185736),
    3: (2.01, 44.210366),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 3.3367e-05, 6.737e-08, -1.2555e-09, -5.7413e-12),
}  # fmt: skip


def rows(d6, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-4088.544, 1.54, 1.7725),  # 1
        (18.404, 3.01, None),
        (43.795, 1.5, 1.72916),
        (25.348, 1.6, None),
        (21.992, 2.5, 1.80518),  # 5
        (53.276, d6, None),
        (18.995, 4.74, 1.51633),
        (-19.372, 1.5, 1.80518),
        (-68.249, 0.7, None),
        (INF, 0.7, None),  # 10
        (14.283, 3.96, 1.5231),
        (-37.333, 0.86, None),
        (-32.023, 2.49, 1.834),
        (26.263, 2.67, None),
        (26.479, 3.03, 1.60342),  # 15
        (-34.097, 8.1, None),
        (-9.377, 1.56, 1.72916),
        (-23.808, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5339195A/example-4")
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
