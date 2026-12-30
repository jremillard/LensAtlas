"""Zoom lens for digital cameras, 9 elements, 7.401 to 20.603 mm, f/1.83 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.37  # no value depends on it

POSITIONS = {  # d2, d7, d8, d15, d17, d19
    1: (1.0, 16.31, 7.95, 4.4, 2.26, 1.0),
    2: (11.03, 6.27, 4.72, 6.39, 3.46, 1.0),
    3: (14.96, 2.35, 1.5, 8.19, 4.9, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (1.005, -0.000126209, -4.85305e-08, -4.45932e-08, 1.67745e-09, -2.22788e-11),
    16: (0.334, -6.24473e-05, -8.90826e-07, 1.91196e-07, -9.31464e-09, 1.51614e-10),
}  # fmt: skip


def rows(d2, d7, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (29.206, 4.9, 1.48749),  # 1
        (310.915, d2, None),
        (32.258, 1.3, 1.84666),
        (8.746, 4.83, None),
        (-29.551, 1.0, 1.48749),  # 5
        (11.332, 3.65, 1.84666),
        (70.822, d7, None),
        (INF, d8, None),
        (18.048, 1.89, 1.58913),
        (128.499, 0.2, None),  # 10
        (13.382, 3.25, 1.7725),
        (-68.503, 0.2, None),
        (16.004, 2.73, 1.741),
        (-100.786, 0.97, 1.84666),
        (6.456, d15, None),  # 15
        (12.889, 3.7, 1.6935),
        (3330.862, d17, None),
        (INF, 3.5, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6510008B1/embodiment-2")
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
