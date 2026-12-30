"""Zoom lens, 7 elements, 1 to 2.825 mm, f/2.88 to 5.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d13, d15
    1: (1.467, 0.785, 0.489, 0.169142),
    2: (0.731, 1.563, 0.419, 0.168913),
    3: (0.24, 2.87, 0.285, 0.168673),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.171398, 0.0193059, -0.264773, 0.0768007),
    7: (0.0, -0.241569, -0.386951, 0.852781, -3.77382),
    8: (0.0, 0.106028, -0.173016, 0.0, 0.0),
    13: (0.0, 0.120524, -0.32664, 0.65005, -0.504031),
}  # fmt: skip


def rows(d5, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (INF, 0.071, 1.883),  # 1
        (0.9913, 0.013, 1.5342),
        (0.9135, 0.251, None),
        (1.4689, 0.157, 1.92286),
        (3.3286, d5, None),  # 5
        (INF, 0.09, None),
        (0.9327, 0.201, 1.61881),
        (-2.3536, 0.086, None),
        (1.8722, 0.336, 1.834),
        (-0.761, 0.052, 1.71736),  # 10
        (0.5695, d11, None),
        (7.14, 0.201, 1.77377),
        (-2.4621, d13, None),
        (INF, 0.103, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7612949B2/table-1")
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
