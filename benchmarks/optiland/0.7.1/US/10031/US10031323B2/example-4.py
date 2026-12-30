"""Zoom lens, 15 elements, 18.04 to 84.96 mm, f/2.94 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.9  # no value depends on it

POSITIONS = {  # d5, d13, d22, d25, d27, d29
    1: (0.58, 16.27, 2.62, 10.43, 0.58, 11.786292),
    2: (10.81, 6.29, 8.56, 4.39, 0.69, 22.729143),
    3: (20.53, 1.28, 14.47, 3.52, 0.58, 25.731998),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.858338, 5.57146e-06, 6.59697e-08, -9.18752e-10, 8.56606e-12),
    14: (-0.176906, -3.0372e-06, -6.37897e-08, -1.81295e-10, 0.0),
    19: (0.624337, 4.57564e-05, 2.09637e-07, -1.19599e-09, 1.23599e-11),
    28: (0.0, -2.30829e-05, 1.71728e-08, 9.5318e-11, -2.74176e-13),
}  # fmt: skip


def rows(d5, d13, d22, d25, d27, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (119.112, 2.0, 1.94595),  # 1
        (63.888, 6.06, 1.6968),
        (1050.812, 0.15, None),
        (36.88, 5.34, 1.6968),
        (143.627, d5, None),  # 5
        (72.821, 1.16, 1.883),
        (12.77, 5.7, None),
        (-28.799, 1.16, 1.883),
        (63.191, 0.13, None),
        (29.919, 3.12, 1.94595),  # 10
        (-54.899, 2.75, None),
        (-20.92, 0.93, 1.854),
        (-90.252, d13, None),
        (21.679, 3.74, 1.6968),
        (90.714, 0.12, None),  # 15
        (19.575, 7.47, 1.59282),
        (-50.307, 0.12, None),
        (62.201, 0.7, 1.84666),
        (15.943, 0.12, None),
        (15.788, 4.18, 1.48749),  # 20
        (-101.48, 1.16, None),
        (INF, d22, None),
        (272.154, 0.7, 1.6968),
        (17.4, 2.09, 1.84666),
        (21.457, d25, None),  # 25
        (-22.11, 0.75, 1.58913),
        (-30.237, d27, None),
        (21.727, 4.89, 1.48749),
        (2085.623, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10031323B2/example-4")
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
