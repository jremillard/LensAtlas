"""Zoom lens, 6 elements, 3.333 to 5.8802 mm, f/2.7964 to 3.6695. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d6, d12, d16
    1: (1.44628, 5.77777, 2.72369, 0.5),
    2: (3.13706, 2.55314, 4.25753, 0.5),
    3: (3.0659, 0.85, 6.03184, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00060691, -2.3148e-06, 2.2461e-07, -1.5913e-09),
    4: (0.0, -0.00059404, -1.08e-05, -2.043e-06, 0.0),
    8: (0.0, -0.00093671, -1.4229e-05, -4.4263e-06, 0.0),
    10: (0.0, -0.0022694, -9.8246e-05, -2.1362e-05, 0.0),
    12: (0.0, 0.00015047, -0.00011013, 7.591e-06, 0.0),
}  # fmt: skip


def rows(d3, d6, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-8.21, 3.5, 1.8061),  # 1
        (INF, 3.5, 1.8061),
        (INF, d3, None),
        (-8.02, 1.34, 1.5891),
        (7.31, 1.11, 1.7552),  # 5
        (79.63, d6, None),
        (INF, 0.1, None),
        (3.96, 3.0, 1.4875),
        (-36.76, 1.14, None),
        (8.53, 1.62, 1.6204),  # 10
        (-3.96, 3.0, 1.74),
        (69.04, d12, None),
        (INF, 1.44, 1.5477),
        (INF, 0.2, None),
        (INF, 0.6, 1.5163),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7085072B2/embodiment-6")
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
