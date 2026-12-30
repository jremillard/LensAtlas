"""Zoom lens, 5 elements, 28 to 56 mm, f/4.6 to 7.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (2.757, 10.363, 7.598302),
    2: (7.569, 5.551, 17.644018),
    3: (11.468, 1.652, 31.327443),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 9.4515e-05, 8.4363e-08, 9.0888e-09, 1.3164e-10),
    10: (0.0, 8.0318e-05, 2.1879e-07, 2.1621e-10, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (13.095, 1.2, 1.84666),  # 1
        (10.859, 0.8, None),
        (10.794, 4.26, 1.48749),
        (25.604, d4, None),
        (INF, 1.8, None),  # 5
        (-6.509, 1.0, 1.80518),
        (-7.653, 1.47, None),
        (-447.632, 3.14, 1.60311),
        (-11.56, d9, None),
        (-13.548, 1.71, 1.5231),  # 10
        (194.729, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353160A/example-1")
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
