"""Zoom lens, 7 elements, 8.25 to 23.35 mm, f/2.88 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (17.441, 7.377, 2.23, 1.979242),
    2: (7.55, 13.255, 2.504, 1.972212),
    3: (1.9, 23.8, 2.475, 1.946714),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.01053, 0.00070921, -8.2927e-06, 1.1566e-07, -7.9377e-10),
    6: (-1.79802, 0.00025005, -1.0578e-06, 1.9996e-08, -9.496e-10),
    14: (0.0, 0.00011572, -5.3451e-06, 1.7214e-07, -2.204e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (124.787, 1.0, 1.816),  # 1
        (7.462, 2.41, None),
        (12.249, 1.76, 1.847),
        (27.84, d4, None),
        (INF, 0.5, None),  # 5
        (8.059, 1.8, 1.806),
        (1609.948, 0.2, None),
        (15.173, 1.49, 1.773),
        (-42.814, 1.29, 1.805),
        (5.607, 1.38, None),  # 10
        (44.681, 1.17, 1.729),
        (-44.701, d12, None),
        (32.271, 1.8, 1.697),
        (-38.5, d14, None),
        (INF, 2.97, 1.516),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6646815B2/example-5")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_group1"] = focal_length(build(table[0:4], first=1))
out["f_group2"] = focal_length(build(table[5:12], first=6))
out["f_group3"] = focal_length(build(table[12:14], first=13))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
