"""Zoom lens, 9 elements, 9 to 54.01 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d9, d11, d20
    1: (1.486, 9.199, 36.03, 0.198808),
    2: (24.028, 13.84, 8.848, 0.1969279),
    3: (36.755, 3.265, 6.694, 0.1889027),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (-82.1789, 0.00028241, 9.7555e-06, -1.2876e-07),
}  # fmt: skip


def rows(d5, d9, d11, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (160.7559, 2.0, 1.80518),  # 1
        (53.123, 6.8798, 1.56965),
        (-159.5377, 0.1525, None),
        (40.0188, 3.75, 1.6935),
        (110.2089, d5, None),  # 5
        (64.7382, 0.7001, 1.883),
        (16.7474, 5.4998, None),
        (-20.8535, 2.4046, 1.6968),
        (-378.9036, d9, None),
        (-69.3141, 2.0, 1.84666),  # 10
        (-35.6896, d11, None),
        (INF, 3.4528, None),
        (8.7239, 7.2235, 1.7495),
        (-42.6034, 0.4864, None),
        (-19.0714, 0.32, 1.84666),  # 15
        (7.2279, 1.5491, None),
        (8.3551, 2.2, 1.60311),
        (-57.2729, 0.438, None),
        (INF, 23.819, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-30")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
