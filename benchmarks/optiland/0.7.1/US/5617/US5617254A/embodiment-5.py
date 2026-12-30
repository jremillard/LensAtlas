"""Zoom lens, 6 elements, 36.051 to 67.881 mm, f/4.3 to 8.1. Optiland 0.7.1.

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

POSITIONS = {  # d9, d13
    1: (7.947, 11.70016),
    2: (4.333, 24.25653),
    3: (1.7, 41.48152),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-12.83811, -0.000123337, 6.13818e-07, -1.07798e-07, 2.66752e-09),
    10: (-10.46612, 9.85754e-05, -2.59363e-06, 1.39722e-07, -9.37474e-10),
    11: (-4.46342, 8.84954e-06, -1.91889e-06, 6.06607e-08, 1.04825e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (9.842, 2.05, 1.48749),  # 1
        (16.064, 1.39, None),
        (-14.639, 1.0, 1.8061),
        (-98.553, 0.8, None),
        (-89.712, 1.56, 1.48749),  # 5
        (-25.735, 0.5, None),
        (36.247, 2.39, 1.51823),
        (-13.007, 0.5, None),
        (INF, d9, None),
        (-37.397, 1.78, 1.80518),  # 10
        (-25.834, 4.32, None),
        (-8.753, 1.5, 1.7433),
        (-30.326, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5617254A/embodiment-5")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
