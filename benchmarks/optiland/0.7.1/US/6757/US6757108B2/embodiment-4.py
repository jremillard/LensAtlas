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
    1: (32.05, 44.74281),
    2: (18.44, 54.47604),
    3: (1.2, 87.22551),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -1.5075e-05, -2.9128e-08, 4.8383e-11, -3.7091e-13, 2.516e-16),
}  # fmt: skip


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (47.844, 1.2, 1.70154),  # 1
        (18.707, 5.66, None),
        (39.07, 1.0, 1.6485),
        (20.897, 4.4, None),
        (33.504, 4.04, 1.78472),  # 5
        (101.702, 0.7, None),
        (147.257, 1.2, 1.52538),
        (63.661, d8, None),
        (31.958, 2.88, 1.61272),
        (-1198.558, 0.1, None),  # 10
        (21.794, 3.07, 1.61405),
        (85.23, 2.82, None),
        (-136.955, 6.93, 1.71736),
        (16.359, 1.08, None),
        (29.478, 5.0, 1.51742),  # 15
        (-35.372, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6757108B2/embodiment-4")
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
