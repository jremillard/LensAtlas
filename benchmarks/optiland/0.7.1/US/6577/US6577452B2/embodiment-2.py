"""Zoom lens, 7 elements, 39.9006 to 123.5027 mm, f/5.75 to 11.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (1.8284, 13.5003, 11.174),
    2: (6.3386, 7.0141, 30.134),
    3: (14.0438, 0.9, 57.5576),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-5.0, -0.00013843, 3.5389e-06, -1.8648e-07, 4.839e-09),
    10: (6.8116, 5.2068e-05, 6.4858e-07, -2.1377e-08, 1.8295e-10),
    11: (6.6, -4.3957e-06, 1.1262e-06, -3.0775e-08, 1.4259e-10),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (23.1391, 2.9, 1.497),  # 1
        (-42.548, 0.8, 1.6727),
        (-146.3675, d3, None),
        (-16.2509, 1.35, 1.83481),
        (33.014, 1.65, 1.62004),  # 5
        (-45.898, 2.85, None),
        (INF, 1.0, None),
        (26.653, 2.1, 1.5145),
        (-14.3813, d9, None),
        (-91.5327, 2.3, 1.68893),  # 10
        (-27.0, 3.55, None),
        (-9.3994, 1.0, 1.804),
        (-63.6912, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6577452B2/embodiment-2")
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
