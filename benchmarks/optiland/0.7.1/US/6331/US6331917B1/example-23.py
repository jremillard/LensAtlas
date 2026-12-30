"""Zoom lens, 9 elements, 2.976 to 8.549 mm, f/2.64 to 3.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.15  # no value depends on it

POSITIONS = {  # d2, d7, d8, d13, d17
    1: (0.45, 6.18, 3.61, 1.07, 2.909384),
    2: (3.82, 2.81, 2.46, 1.67, 3.461642),
    3: (5.95, 0.68, 0.59, 2.49, 4.521775),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -0.00268388, 8.86517e-05, -6.80012e-05, 1.654e-05, -1.50666e-06),
}  # fmt: skip


def rows(d2, d7, d8, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (12.405, 1.98, 1.48749),  # 1
        (INF, d2, None),
        (15.574, 0.45, 1.84666),
        (3.425, 1.88, None),
        (-11.707, 0.43, 1.48749),  # 5
        (4.402, 1.51, 1.84666),
        (34.871, d7, None),
        (INF, d8, None),
        (4.077, 1.55, 1.58913),
        (-12.99, 0.09, None),  # 10
        (6.194, 1.4, 1.7725),
        (36.559, 0.41, 1.84666),
        (2.869, d13, None),
        (7.598, 1.14, 1.804),
        (-10.188, 0.41, None),  # 15
        (-6.224, 0.45, 1.84666),
        (-9.384, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6331917B1/example-23")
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
