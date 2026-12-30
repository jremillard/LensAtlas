"""Zoom lens, 15 elements, 18.54 to 34.09 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d18, d26
    1: (17.17, 0.97, 8.09, 38.486279),
    2: (4.95, 5.65, 3.41, 48.061066),
    3: (1.03, 8.15, 0.91, 54.594232),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.065e-06, -4.514e-10, -1.415e-12, 6.497e-15),
    26: (0.0, 9.732e-06, 1.503e-08, 1.014e-11, 1.813e-13),
}  # fmt: skip


def rows(d7, d12, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (66.61, 2.2, 1.7725),  # 1
        (19.5, 14.21, None),
        (-49.03, 2.2, 1.7859),
        (-51.7, 5.27, None),
        (-42.65, 1.2, 1.83481),  # 5
        (-10141.3, 2.26, 1.84666),
        (-78.23, d7, None),
        (113.2, 1.1, 1.84666),
        (30.25, 4.6, 1.48749),
        (-59.58, 0.15, None),  # 10
        (34.66, 4.35, 1.62004),
        (-77.21, d12, None),
        (INF, 3.08, None),
        (-46.81, 1.29, 1.883),
        (373.45, 1.63, None),  # 15
        (-46.63, 1.28, 1.713),
        (29.87, 4.35, 1.84666),
        (-111.1, d18, None),
        (30.51, 6.68, 1.6968),
        (-35.74, 1.0, 1.76182),  # 20
        (-116.4, 0.2, None),
        (31.43, 1.31, 1.80518),
        (21.79, 2.97, None),
        (81.54, 8.84, 1.60311),
        (-19.64, 1.6, 1.80518),  # 25
        (-54.29, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5710669A/example-3")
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
