"""Zoom lens, 7 elements, 28.388 to 54.875 mm, f/3.9 to 7.6. Optiland 0.7.1.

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

POSITIONS = {  # d10, d14
    1: (12.2037, 7.014405),
    2: (6.3517, 20.838653),
    3: (2.5843, 38.042297),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -5.08e-05, -1.729e-07, 0.0, 0.0),
    11: (0.0, 3.664e-05, 3.448e-07, -1.171e-09, 1.821e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (22.0356, 1.507, 1.64),  # 1
        (8.5229, 3.7674, None),
        (10.7075, 4.1441, 1.60717),
        (-37.7683, 0.7535, None),
        (-15.5873, 1.8837, 1.80384),  # 5
        (11.6772, 4.1441, 1.51454),
        (-17.5812, 0.2512, None),
        (-143.1975, 3.1395, 1.58913),
        (-12.263, 1.4652, None),
        (INF, d10, None),  # 10
        (-43.4284, 3.0139, 1.7424),
        (-27.6061, 5.2744, None),
        (-10.9566, 1.507, 1.6968),
        (-56.8827, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633760A/embodiment-17")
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
