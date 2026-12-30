"""Zoom lens, 7 elements, 5.25 to 14.86 mm, f/2.85 to 5.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d11, d17
    1: (10.681, 4.241, 1.006173),
    2: (4.29, 8.031, 1.011064),
    3: (0.5, 14.427, 0.9969564),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.00103034, -7.88083e-05, 6.96294e-06, -1.47155e-07),
    4: (0.0, 0.0001, -9.68635e-05, 8.15844e-06, -2.41075e-07),
    7: (0.0, -0.000917554, 6.15719e-07, -7.55999e-06, 9.12229e-07),
    8: (0.0, -3.76849e-05, 1.68281e-05, -8.68074e-06, 1.20926e-06),
    12: (0.0, -0.000901211, 0.000113451, -7.78351e-06, 1.90649e-07),
    13: (0.0, -0.000432058, 6.6645e-05, -4.44144e-06, 1.03362e-07),
}  # fmt: skip


def rows(d6, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (620.453, 0.55, 1.6968),  # 1
        (5.5, 0.847, None),
        (9.271, 1.0, 1.5247),
        (5.835, 1.0, None),
        (8.224, 1.368, 1.8061),  # 5
        (26.403, d6, None),
        (5.967, 2.248, 1.5247),
        (-14.376, 0.2, None),
        (5.554, 1.487, 1.834),
        (-15.338, 0.5, 1.78472),  # 10
        (3.183, d11, None),
        (12.692, 1.983, 1.5247),
        (-15.994, 1.1, None),
        (INF, 0.7, 1.44524),
        (INF, 0.6, None),  # 15
        (INF, 0.5, 1.56883),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6992835B2/embodiment-1")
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
