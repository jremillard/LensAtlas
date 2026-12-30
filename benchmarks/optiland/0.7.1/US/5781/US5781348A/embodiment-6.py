"""Zoom lens, 13 elements, 38.99 to 184.266 mm, f/4.05 to 11.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1569, 5.0452, 2.4697, 17.6099, 7.951),
    2: (13.4164, 3.0718, 4.4431, 10.3507, 28.0463),
    3: (31.3238, 1.5181, 5.9968, 1.8987, 74.1264),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.6687, -1.8842e-05, -9.3456e-08, -3.7395e-10, 1.029e-11),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (60.01206, 4.039, 1.48749),  # 1
        (-52.29252, 1.389, 1.86074),
        (-86.55245, d3, None),
        (-44.58813, 1.01, 1.84042),
        (21.23473, 0.884, None),  # 5
        (18.10575, 2.903, 1.76182),
        (-58.17945, 0.757, None),
        (-20.44479, 1.01, 1.84042),
        (-497.50686, d9, None),
        (-578.28121, 2.272, 1.5168),  # 10
        (-19.02114, d11, None),
        (INF, 2.272, None),
        (-42.0736, 1.262, 1.58518),
        (-63.1068, 0.379, None),
        (27.57729, 3.66, 1.48749),  # 15
        (-15.48975, 1.01, 1.86074),
        (-26.09981, 1.767, None),
        (-37.31372, 1.641, 1.49108),
        (-27.41089, d19, None),
        (-93.48459, 3.282, 1.80458),  # 20
        (-20.84985, 2.272, None),
        (-17.45299, 1.262, 1.835),
        (-142.31147, 2.903, None),
        (-22.20848, 1.515, 1.788),
        (-133.79268, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5781348A/embodiment-6")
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
