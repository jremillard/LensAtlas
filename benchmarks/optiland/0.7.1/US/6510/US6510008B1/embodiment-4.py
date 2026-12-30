"""Zoom lens for digital cameras, 10 elements, 7.107 to 19.981 mm, f/2.06 to 2.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.36  # no value depends on it

POSITIONS = {  # d2, d7, d13, d18, d20
    1: (0.77, 38.42, 1.87, 0.7, 1.0),
    2: (24.92, 13.67, 2.21, 1.58, 1.0),
    3: (36.37, 1.93, 2.13, 2.14, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -6.61131e-05, 9.06473e-07, -1.17562e-07, 2.92652e-09),
    17: (0.0, -0.000151625, 6.69952e-06, -8.83129e-08, 0.0),
}  # fmt: skip


def rows(d2, d7, d13, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (48.47, 7.48, 1.48749),  # 1
        (336.818, d2, None),
        (57.531, 1.2, 1.84666),
        (16.239, 8.63, None),
        (-38.244, 1.18, 1.48749),  # 5
        (21.265, 4.53, 1.84666),
        (224.764, d7, None),
        (INF, 1.94, None),
        (44.973, 1.54, 1.58913),
        (-39.732, 0.1, None),  # 10
        (6.394, 1.54, 1.7725),
        (8.307, 1.11, 1.84666),
        (5.01, d13, None),
        (7.445, 3.26, 1.7725),
        (-14.514, 1.78, 1.62004),  # 15
        (5.146, 3.34, None),
        (8.689, 2.98, 1.48749),
        (-30.459, d18, None),
        (INF, 3.5, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6510008B1/embodiment-4")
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
