"""Zoom lens, 15 elements, 29 to 68 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d21, d27
    1: (44.65, 1.87, 15.58, 39.870129),
    2: (13.61, 12.75, 7.91, 47.544091),
    3: (2.97, 21.91, 1.9, 53.548695),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.1, 3.2045e-06, 3.4954e-10, 2.0117e-12, 2.7659e-16),
}  # fmt: skip


def rows(d7, d15, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (109.125, 2.0, 1.7725),  # 1
        (30.621, 0.13, 1.5201),
        (28.008, 10.45, None),
        (-894.0, 2.0, 1.72916),
        (50.854, 0.2, None),  # 5
        (43.0, 5.5, 1.84666),
        (134.343, d7, None),
        (3898.795, 5.35, 1.7725),
        (-37.77, 1.5, 1.71736),
        (-171.0, 0.1, None),  # 10
        (35.991, 1.7, 1.80518),
        (23.588, 8.92, 1.48749),
        (208.36, 0.1, None),
        (47.0, 4.46, 1.7725),
        (365.98, d15, None),  # 15
        (INF, 1.68, None),
        (-762.0, 3.59, 1.84666),
        (-35.114, 1.5, 1.744),
        (66.339, 3.0, None),
        (-37.256, 1.79, 1.8061),  # 20
        (-62.13, d21, None),
        (-107.048, 5.04, 1.5924),
        (-26.608, 0.1, None),
        (57.346, 4.07, 1.5924),
        (-101.4, 2.47, None),  # 25
        (-28.799, 1.5, 1.7552),
        (-112.103, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5568323A/embodiment-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
