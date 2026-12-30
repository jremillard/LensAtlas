"""Zoom lens, 7 elements, 39.348 to 77.196 mm, f/4.65 to 6.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (14.39, 7.546),
    2: (7.747, 23.372),
    3: (3.0, 45.559),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 1.3944e-05, 6.9628e-08, -4.6929e-13),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (20.7232, 2.3325, 1.713),  # 1
        (86.5597, 1.5167, None),
        (-22.5439, 3.1266, 1.834),
        (40.608, 2.917, None),
        (-603.1115, 2.5863, 1.58313),  # 5
        (-18.4149, 0.15, None),
        (33.0165, 2.5265, 1.50137),
        (-44.5971, 0.8, None),
        (INF, d9, None),
        (-65.8544, 2.5259, 1.5005),  # 10
        (-21.6372, 0.3575, None),
        (-40.4041, 1.3127, 1.5005),
        (176.947, 6.0356, None),
        (-12.4911, 1.6, 1.741),
        (-30.2214, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5109299A/embodiment-1")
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
