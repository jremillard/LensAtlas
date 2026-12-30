"""Zoom lens, 10 elements, 36.2 to 68 mm, f/2.8 to 3.6. Optiland 0.7.1.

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

POSITIONS = {  # d7, d15, d18
    1: (40.56, 1.3, 36.993222),
    2: (17.8, 8.32, 36.993411),
    3: (2.0, 17.48, 36.987005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.0867e-06, 3.8254e-09, -7.569e-12, 1.1202e-14),
}  # fmt: skip


def rows(d7, d15, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (63.008, 2.0, 1.834),  # 1
        (25.021, 8.47, None),
        (657.128, 0.2, 1.58921),
        (657.128, 1.9, 1.7725),
        (82.683, 0.1, None),  # 5
        (35.27, 5.07, 1.80518),
        (80.294, d7, None),
        (33.498, 3.91, 1.7725),
        (-380.69, 2.7, None),
        (25.346, 3.44, 1.7725),  # 10
        (107.426, 0.96, None),
        (-171.983, 6.86, 1.80518),
        (17.562, 4.49, None),
        (155.604, 2.61, 1.58144),
        (-37.313, d15, None),  # 15
        (-98.218, 1.81, 1.6727),
        (-55.574, 1.5, 1.6968),
        (-135.135, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5035492A/example-5")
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
