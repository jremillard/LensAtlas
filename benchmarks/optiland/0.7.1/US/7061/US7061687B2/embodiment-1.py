"""Zoom lens, 6 elements, 2.3 to 6.44 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.12  # no value depends on it

POSITIONS = {  # d4, d8, d12, d14
    1: (3.501, 0.792, 0.75, 0.35),
    2: (1.713, 0.992, 2.338, 0.35),
    3: (0.867, 1.46, 2.716, 0.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0023522, -0.0019542, 0.00045872, -0.00040448),
    4: (-1.004, 0.0049833, -0.022764, 0.011914, -0.0065788),
    6: (0.89352, -0.024343, -0.011284, 0.0036955, -0.0038957),
    9: (0.0, -0.037955, -0.045301, 0.39854, -0.35193),
    10: (0.0, 0.0040338, -0.068512, 0.50097, -0.32677),
    11: (0.0, -0.0075311, -0.13475, 0.19807, -0.032229),
    12: (0.0, -0.027873, 0.024173, -0.047793, 0.041961),
}  # fmt: skip


def rows(d4, d8, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (4.636, 0.5, 1.5168),  # 1
        (1.4, 0.6, None),
        (3.033, 0.5, 1.52996),
        (1.852, d4, None),
        (INF, 0.17, None),  # 5
        (2.178, 0.97, 1.6935),
        (-1.846, 0.45, 1.7552),
        (-3.157, d8, None),
        (-4.373, 0.5, 1.82114),
        (9.706, 1.22, None),  # 10
        (-3.495, 0.5, 1.52996),
        (-4.623, d12, None),
        (INF, 0.5, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7061687B2/embodiment-1")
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
