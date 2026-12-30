"""Zoom lens, 6 elements, 6.15 to 23.5 mm, f/3.98 to 7.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 7
EPD = 0.31  # no value depends on it

POSITIONS = {  # d2, d6, d11, d15
    1: (11.3727, 0.3, 1.9329, 1.0),
    2: (6.0114, 0.4643, 7.1298, 1.0),
    3: (1.35, 1.328, 10.9277, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000234607, 2.12045e-05, -8.14995e-06, 4.61674e-07),
    12: (0.0, -0.00148844, -0.000362969, 2.75344e-05, -1.4769e-06),
}  # fmt: skip


def rows(d2, d6, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (38.8343, 0.8, 1.59142),  # 1
        (5.0332, d2, None),
        (8.5815, 1.1, 1.76078),
        (-20.4841, 0.1, None),
        (3.3532, 1.3, 1.48914),  # 5
        (13.0565, d6, None),
        (INF, 1.0, None),
        (-24.8985, 0.8, 1.85504),
        (2.3282, 1.316, None),
        (5.139, 1.229, 1.51872),  # 10
        (-42.5979, d11, None),
        (-9.7004, 2.2, 1.75457),
        (-4.4607, 0.5, None),
        (INF, 3.05, 1.51872),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999329A/table-4")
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
