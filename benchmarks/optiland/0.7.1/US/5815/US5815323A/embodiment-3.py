"""Zoom lens, 14 elements, 5.97 to 56.8 mm, f/0.9 to 1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (1.0, 34.3, 3.13, 0.0),
    2: (22.39, 8.48, 7.56, 0.0),
    3: (33.39, 4.23, 0.8, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    27: (0.0, 3.9268e-05, 6.5465e-08, -7.1951e-10, 5.7682e-11),
}  # fmt: skip


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (115.143, 2.0, 1.80518),  # 1
        (45.488, 11.0, 1.60311),
        (-286.279, 0.1, None),
        (45.18, 5.7, 1.7725),
        (178.536, d5, None),  # 5
        (87.668, 1.5, 1.804),
        (15.4, 5.08, None),
        (-20.714, 1.5, 1.7725),
        (16.928, 3.7, 1.84666),
        (-395.12, d10, None),  # 10
        (-26.889, 1.5, 1.72916),
        (-180.438, d12, None),
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),
        (INF, 2.8, None),  # 15
        (138.372, 5.4, 1.6968),
        (-27.374, 0.1, None),
        (30.972, 4.3, 1.48749),
        (-2288.686, 3.25, None),
        (-26.058, 1.7, 1.84666),  # 20
        (-61.063, 7.59, None),
        (29.575, 4.7, 1.58913),
        (-296.899, 0.1, None),
        (16.37, 4.6, 1.48749),
        (30.245, 4.08, None),  # 25
        (20.774, 1.4, 1.84666),
        (10.099, 1.37, None),
        (15.41, 5.7, 1.6968),
        (-49.051, 4.92, None),
        (INF, 5.7, 1.49782),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815323A/embodiment-3")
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
