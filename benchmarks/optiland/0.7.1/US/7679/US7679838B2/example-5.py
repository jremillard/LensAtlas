"""Zoom lens, 5 elements, 6.15 to 23.04 mm, f/2.94 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d7, d9
    1: (12.29, 7.0, 1.23),
    2: (2.55, 5.9, 8.32),
    3: (0.4, 6.81, 13.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.41503, -0.000546848, -3.65969e-06, 2.40296e-06, -6.43745e-08),
    3: (-47.4441, 0.000888447, -0.000108982, 8.84567e-06, -2.15931e-07),
    4: (-0.132444, 0.000353655, -4.40118e-06, 1.48538e-06, -2.92524e-07),
    7: (0.614058, 0.00414284, 0.00038265, -1.78107e-06, 6.80456e-06),
    8: (0.0, 7.72276e-05, -5.37428e-06, 1.4078e-06, -8.55542e-08),
}  # fmt: skip


def rows(d3, d7, d9):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-11.676, 0.7, 1.58313),  # 1
        (8.457, 0.48, 1.63267),
        (16.203, d3, None),
        (4.185, 2.25, 1.7725),
        (-18.301, 0.15, None),  # 5
        (-64.598, 0.58, 1.84666),
        (6.293, d7, None),
        (8.691, 1.37, 1.68893),
        (12.0, d9, None),
        (INF, 1.0, 1.51633),  # 10
        (INF, 0.46, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7679838B2/example-5")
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
