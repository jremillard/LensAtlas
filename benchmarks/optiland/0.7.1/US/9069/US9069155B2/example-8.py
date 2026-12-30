"""Zoom lens, 13 elements, 4.7 to 79.93 mm, f/1.7 to 2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d19, d25
    1: (0.85, 25.69, 8.23, 7.74),
    2: (25.18, 1.36, 10.56, 5.42),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (0.195274, -0.0028762923, 0.00037600439, 3.1505834e-05, 2.0429052e-07, -1.079574e-06, -3.3276843e-07, -1.6978683e-08, 2.4854246e-08),
    14: (0.16158, -0.0030498151, 0.00020345542, 1.4388915e-05, -2.4200859e-06, -1.0467859e-06, -2.6276862e-07, -2.9600901e-08, 2.4600012e-08),
    17: (0.024165, 0.00013934992, 3.2634233e-05, 1.8815609e-05, 4.0928146e-07, -5.6630787e-07, -5.8924489e-08, 3.339226e-08, -2.7671859e-09),
}  # fmt: skip


def rows(d7, d14, d19, d25):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (52.4897, 1.4, 1.92286),  # 1
        (32.548, 5.01, 1.497),
        (135.7237, 0.1, None),
        (39.3757, 3.5, 1.62299),
        (125.4396, 0.1, None),  # 5
        (28.7292, 3.3, 1.713),
        (68.1394, d7, None),
        (55.0733, 0.7, 1.90366),
        (5.6493, 3.25, None),
        (-22.6969, 0.71, 1.883),  # 10
        (12.4053, 2.8, 1.92286),
        (-29.7524, 0.1, None),
        (25.0, 0.9, 1.50957),
        (20.0, d14, None),
        (INF, 1.4, None),  # 15
        (10.1643, 3.2, 1.80348),
        (63.9323, 0.1, None),
        (10.2, 0.64, 1.94595),
        (7.15, d19, None),
        (20.0335, 3.2, 1.48749),  # 20
        (-10.4871, 0.2, None),
        (-9.369, 0.68, 1.84666),
        (-23.449, 0.16, None),
        (-68.8004, 1.95, 1.713),
        (-14.3006, d25, None),  # 25
        (INF, 1.61, 1.5168),
        (INF, 1.36, None),
        (INF, 0.32, 1.5168),
        (INF, 1.83, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9069155B2/example-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
