"""Zoom lens, 6 elements, 52.5 to 9.25 mm, f/2 to 1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d12, d14
    1: (33.365, 1.0, 11.5, 5.0, 19.343527),
    2: (15.976, 18.389, 9.268, 7.232, 19.344882),
    3: (1.2, 33.165, 11.473, 5.027, 19.345024),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -7.8998e-05, -4.8403e-07, -7.143e-09),
    10: (0.0, -5.7308e-05, 1.9747e-07, -6.5991e-09),
    12: (0.0, -1.0183e-05, 2.2653e-08, -2.0323e-09),
}  # fmt: skip


def rows(d4, d8, d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (29.279, 1.5, 1.84666),  # 1
        (21.375, 1.4, None),
        (22.873, 5.2, 1.713),
        (149.991, d4, None),
        (319.484, 1.2, 1.7725),  # 5
        (8.318, 5.1, None),
        (182.368, 2.0, 1.84666),
        (-58.238, d8, None),
        (INF, d9, None),
        (30.8, 7.5, 1.618),  # 10
        (-10.681, 1.5, 1.84666),
        (-16.904, d12, None),
        (INF, 5.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-25")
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
