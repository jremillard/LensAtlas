"""Zoom lens, 8 elements, 39.145 to 111.572 mm, f/4 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16
    1: (1.575, 1.661, 18.35, 7.0),
    2: (11.652, 1.218, 8.717, 26.136),
    3: (17.377, 2.462, 1.747, 57.526),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (35.484, -0.0002994, 1.634e-06, -2.508e-08, -7.12e-11),
    10: (-43.497, -5.346e-05, 2.013e-07, 6.173e-09, -7.633e-11),
    13: (-0.089, 1.807e-06, -1.004e-08, 1.698e-09, -9.591e-12),
    14: (0.865, 1.629e-06, -1.946e-08, 1.739e-09, -5.075e-12),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (22.947, 1.1, 1.83769),  # 1
        (17.194, 0.1, None),
        (16.907, 3.183, 1.67383),
        (44.167, d4, None),
        (234.183, 0.8, 1.83918),  # 5
        (8.684, 3.674, 1.84666),
        (58.173, d7, None),
        (INF, 3.377, None),
        (-48.324, 2.678, 1.79644),
        (32.837, 0.1, None),  # 10
        (39.986, 5.581, 1.65439),
        (-12.238, d12, None),
        (-27.973, 3.53, 1.84666),
        (-19.303, 1.365, None),
        (-15.546, 1.5, 1.6968),  # 15
        (267.515, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687401A/table-2")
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
