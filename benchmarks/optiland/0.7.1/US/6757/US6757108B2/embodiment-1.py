"""Zoom lens, 8 elements, 29 to 77 mm, f/3.3 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16
    1: (32.48, 44.98388),
    2: (18.1, 55.25187),
    3: (1.2, 87.31347),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -1.5736e-05, -2.5379e-08, 2.4583e-11, -3.5828e-13, 3.3124e-16),
}  # fmt: skip


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (51.341, 1.2, 1.70154),  # 1
        (18.959, 5.6, None),
        (40.514, 1.0, 1.6485),
        (20.927, 4.22, None),
        (33.704, 4.02, 1.78472),  # 5
        (102.71, 0.2, None),
        (93.259, 1.8, 1.52538),
        (57.389, d8, None),
        (32.433, 2.83, 1.61272),
        (-1700.364, 0.1, None),  # 10
        (21.428, 3.08, 1.61405),
        (80.609, 2.83, None),
        (-143.585, 6.75, 1.71736),
        (16.357, 1.04, None),
        (29.457, 5.0, 1.51742),  # 15
        (-35.348, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6757108B2/embodiment-1")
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
