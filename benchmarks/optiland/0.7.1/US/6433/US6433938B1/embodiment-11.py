"""Zoom lens, 12 elements, 28.967 to 135.28 mm, f/4.928 to 7.177. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d20, d24
    1: (0.9, 17.536, 10.138, 38.288),
    2: (16.214, 8.141, 3.951, 58.5),
    3: (32.97, 1.386, 0.855, 75.361),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -2.566e-05, -4.963e-08, -3.0611e-11, -8.3544e-14),
}  # fmt: skip


def rows(d5, d13, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (213.992, 2.7, 1.80518),  # 1
        (52.239, 6.75, 1.56384),
        (-274.542, 0.2, None),
        (43.295, 4.6, 1.60562),
        (194.322, d5, None),  # 5
        (228.798, 1.6, 1.7725),
        (15.51, 4.358, None),
        (-53.699, 1.5, 1.713),
        (37.564, 0.2, None),
        (26.272, 3.45, 1.84666),  # 10
        (-104.639, 0.85, None),
        (-38.725, 1.35, 1.7725),
        (-6672.969, d13, None),
        (INF, 1.0, None),
        (44.199, 2.8, 1.48749),  # 15
        (-46.651, 0.2, None),
        (28.178, 2.8, 1.48749),
        (-602.831, 4.212, None),
        (-33.98, 1.54, 1.80809),
        (-215.45, d20, None),  # 20
        (36.879, 4.9, 1.51633),
        (-42.083, 8.329, None),
        (-251.989, 1.7, 1.762),
        (104.273, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433938B1/embodiment-11")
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
