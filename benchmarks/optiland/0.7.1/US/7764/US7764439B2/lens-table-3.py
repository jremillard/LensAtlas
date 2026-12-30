"""Zoom lens, 8 elements, 6.75 to 32.87 mm, f/3 to 4.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (1.1, 9.88, 2.3, 6.35),
    2: (3.63, 7.01, 2.03, 7.66),
    3: (6.06, 5.07, 3.5, 7.5),
    4: (6.96, 2.15, 4.4, 9.5),
    5: (7.77, 0.9, 13.69, 6.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.021, -1.64953e-06, -2.18106e-06, 3.97851e-08, -2.74721e-10, 0.0),
    4: (-9.819, 3.43636e-05, -2.17278e-06, 5.80156e-08, -4.92448e-10, 0.0),
    5: (-12.89, -0.000133301, -3.88146e-05, 5.02008e-06, -2.50613e-07, 4.52217e-09),
    6: (-2.045, 0.00273519, -0.000156414, 1.52452e-05, -9.82184e-07, 2.57069e-08),
    12: (-53.993, 0.0010205, -0.000134485, 9.98105e-06, 2.87707e-08, 0.0),
    14: (0.0, 0.00243305, 0.000183327, 8.10775e-06, 0.0, 0.0),
    15: (-2810.3, -0.000209125, -4.66061e-05, 2.11256e-06, -1.51596e-07, 0.0),
    16: (7.021, -0.000620436, -2.26702e-06, -1.11042e-06, -1.01627e-08, 0.0),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-207.236, 0.8, 2.00069),  # 1
        (26.58, 0.2, None),
        (12.563, 4.0, 1.7432),
        (-22.139, d4, None),
        (-10.191, 0.9, 1.7725),  # 5
        (4.658, 1.07, None),
        (7.375, 1.7, 1.92286),
        (15.578, d8, None),
        (INF, 0.1, None),
        (4.901, 2.5, 1.72916),  # 10
        (-16.435, 0.7, 1.84666),
        (18.98, 0.57, None),
        (18.09, 1.0, 1.84666),
        (13.407, d14, None),
        (82.9, 1.9, 1.73077),  # 15
        (-29.635, d16, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7764439B2/lens-table-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
