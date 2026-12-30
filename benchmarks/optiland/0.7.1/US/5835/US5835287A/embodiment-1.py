"""Zoom lens, 4 elements, 38.934 to 61.109 mm, f/7.5 to 9.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9
    1: (6.557, 15.112, 40.071179),
    2: (5.346, 7.807, 47.376144),
    3: (5.493, 1.606, 53.577853),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.16658e-05, 5.26325e-09, -4.50842e-11, -1.14219e-12),
    8: (0.0, -0.00016104, 1.18909e-06, -1.06506e-07, 1.56337e-09),
}  # fmt: skip


def rows(d2, d4, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-112.6286, 1.512, 1.7725),  # 1
        (31.0834, d2, None),
        (23.3061, 2.772, 1.49108),
        (50.2256, d4, None),
        (INF, 1.26, None),  # 5
        (14.0516, 2.772, 1.618),
        (-162.656, 6.678, None),
        (-101.6122, 1.638, 1.58518),
        (26.8793, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835287A/embodiment-1")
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
