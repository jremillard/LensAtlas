"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (32.167, 32.6),
    2: (13.825, 43.8),
    3: (2.257, 61.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2396, 1.5701e-06, 4.9298e-09, -8.2827e-11, 0.0),
    6: (0.0, 6.0138e-07, 3.6793e-08, 7.2518e-11, 1.3366e-11),
    11: (0.0, -0.0001199, -7.1125e-07, -1.7743e-08, 0.0),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (88.028, 1.8, 1.795),  # 1
        (16.547, 7.07, None),
        (24.093, 3.8, 1.7847),
        (39.821, d4, None),
        (INF, 1.0, None),  # 5
        (12.815, 4.53, 1.58267),
        (-19.574, 1.5, 1.7618),
        (112.0, 1.68, None),
        (63.236, 6.1, 1.60311),
        (-40.259, 3.59, None),  # 10
        (-16.931, 1.8, 1.72916),
        (-96.388, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-14")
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
