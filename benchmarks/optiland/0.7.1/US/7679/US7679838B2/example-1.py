"""Zoom lens, 5 elements, 6.12 to 17.81 mm, f/2.94 to 5.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d7, d9
    1: (10.51, 1.13, 7.77),
    2: (4.0, 1.73, 12.23),
    3: (1.36, 2.08, 17.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-101.5047, -0.000610011, 6.09797e-05, -9.27463e-07, -1.47183e-08),
    3: (-0.541522, 0.000866666, -9.11009e-05, 1.43989e-05, -4.96888e-07),
    4: (-0.664615, -0.00161924, -7.11117e-05, -1.21187e-05, 7.87576e-07),
    7: (-0.535901, 0.00356433, 5.78051e-05, -0.000124121, 1.17623e-06),
    8: (0.0, 0.00523646, 0.000282215, -1.78764e-05, 5.89986e-07),
    9: (-11.96716, 0.0019943, 0.000249598, 2.08708e-05, 0.0),
}  # fmt: skip


def rows(d3, d7, d9):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-18.386, 0.6, 1.48749),  # 1
        (4.824, 0.34, 1.63555),
        (6.269, d3, None),
        (4.114, 2.35, 1.58313),
        (-10.675, 0.18, None),  # 5
        (9.909, 0.67, 1.7552),
        (2.955, d7, None),
        (17.454, 1.41, 1.71999),
        (-13.255, d9, None),
        (INF, 1.0, 1.51633),  # 10
        (INF, 0.45, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7679838B2/example-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
