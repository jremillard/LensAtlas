"""Zoom lens, 10 elements, 5 to 15 mm, f/2.79 to 3.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d17, d21
    1: (12.36, 0.891, 1.201876),
    2: (4.146, 6.019, 1.204571),
    3: (0.8, 12.287, 1.208404),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0014896, -7.7366e-05, 2.2258e-06),
    4: (0.0, 0.0010851, -7.2877e-05, 1.7235e-06),
    14: (0.0, 0.00049687, 0.00037785, -1.2728e-05),
    15: (0.0, 0.0036388, 0.00031081, 3.328e-06),
    17: (0.0, -0.00096914, 5.7013e-06, 3.2987e-06),
}  # fmt: skip


def rows(d6, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (13.015, 0.8, 1.85),  # 1
        (5.379, 3.0, None),
        (-16.773, 0.8, 1.522),
        (22.729, 0.8, None),
        (13.773, 1.5, 1.84666),  # 5
        (92.478, d6, None),
        (INF, 0.6, None),
        (12.752, 2.183, 1.7545),
        (-40.474, 0.1, None),
        (5.681, 2.991, 1.651),  # 10
        (-64.723, 0.01, 1.514),
        (-64.723, 0.735, 1.84666),
        (6.146, 1.351, None),
        (-8.613, 1.5, 1.5834),
        (-5.19, 1.15, None),  # 15
        (-5.61, 1.0, 1.84666),
        (-11.463, d17, None),
        (14.286, 1.8, 1.7433),
        (-39.143, 0.729, None),
        (INF, 2.0, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6452729B2/example-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
