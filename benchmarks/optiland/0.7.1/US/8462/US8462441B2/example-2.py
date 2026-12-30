"""Zoom lens, 12 elements, 6.9 to 68.2 mm, f/2.88 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.35  # no value depends on it

POSITIONS = {  # d5, d13, d18, d20, d22
    1: (0.6, 27.52, 10.94, 11.17, 0.595529),
    2: (15.72, 12.4, 4.89, 17.22, 0.592453),
    3: (25.52, 2.6, 9.33, 12.78, 0.518435),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -3.3913e-05, -1.4062e-05, 1.5279e-06, -8.4933e-08, 1.6893e-09),
    14: (0.0, -0.00014674, 4.3937e-07, -1.6475e-07, -7.3812e-10, 0.0),
    15: (0.0, -2.4026e-06, 1.3242e-06, -2.4342e-07, 1.6029e-09, 0.0),
    19: (0.0, -1.7041e-05, 2.7531e-06, -1.7554e-07, -9.7651e-10, 0.0),
    20: (0.0, 5.1621e-05, 4.1212e-06, -2.3017e-07, 1.9175e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (70.213, 1.1, 1.846),  # 1
        (31.474, 4.24, 1.497),
        (-103.743, 0.2, None),
        (24.372, 2.7, 1.835),
        (53.725, d5, None),  # 5
        (99.413, 0.8, 1.883),
        (6.487, 0.05, 1.513),
        (6.297, 2.87, None),
        (-16.684, 0.6, 1.834),
        (30.23, 0.2, None),  # 10
        (15.423, 2.64, 1.805),
        (-15.423, 0.6, 1.729),
        (-37.367, d13, None),
        (13.063, 2.8, 1.583),
        (-19.067, 3.0, None),  # 15
        (42.064, 1.43, 1.497),
        (-60.498, 0.6, 1.846),
        (15.432, d18, None),
        (23.348, 2.14, 1.487),
        (-23.348, d20, None),  # 20
        (INF, 1.6, 1.516),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462441B2/example-2")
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
