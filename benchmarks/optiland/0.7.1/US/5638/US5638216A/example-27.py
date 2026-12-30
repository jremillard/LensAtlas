"""Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to 2.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d20
    1: (0.16, 2.36, 0.93, 0.923928),
    2: (1.51, 1.02, 0.35, 1.504597),
    3: (2.29, 0.23, 1.02, 0.8489342),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.03854, -0.03128, -0.001286, -0.0004591),
    18: (0.1331, -0.001383, 0.00941, -0.02994),
}  # fmt: skip


def rows(d5, d11, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (7.719, 0.1639, 1.80518),  # 1
        (3.289, 0.7377, 1.60311),
        (-15.845, 0.0328, None),
        (2.461, 0.459, 1.6935),
        (5.307, d5, None),  # 5
        (4.329, 0.082, 1.7725),
        (0.937, 0.4167, None),
        (-1.504, 0.082, 1.6968),
        (1.791, 0.1803, None),
        (2.348, 0.2295, 1.84666),  # 10
        (-40.324, d11, None),
        (INF, 0.1967, None),
        (2.521, 0.541, 1.58313),
        (-4.353, d14, None),
        (3.377, 0.082, 1.84666),  # 15
        (1.292, 0.0207, None),
        (1.372, 0.6885, 1.58313),
        (-2.538, 0.7705, None),
        (INF, 0.8689, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-27")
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
