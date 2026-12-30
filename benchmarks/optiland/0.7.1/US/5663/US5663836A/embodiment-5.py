"""Zoom lens, 4 elements, 28 to 60 mm, f/4.6 to 6.78. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9
    1: (34.863, 37.7),
    2: (17.308, 46.5),
    3: (5.335, 59.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0227, 8.9503e-06, -2.2491e-08, 2.2777e-11, 0.0),
    2: (-0.154, 5.9062e-06, 2.1591e-08, -2.2459e-10, 0.0),
    6: (0.2248, -2.6776e-05, 1.6761e-07, -7.9024e-09, 6.4742e-11),
    8: (0.6355, -0.00013223, -1.1823e-06, 3.0622e-09, -3.5826e-10),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (122.782, 1.8, 1.70154),  # 1
        (16.302, 6.78, None),
        (22.211, 3.4, 1.80518),
        (34.082, d4, None),
        (INF, 1.0, None),  # 5
        (11.702, 11.99, 1.497),
        (-141.307, 1.12, None),
        (-67.225, 1.75, 1.72151),
        (54.919, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-5")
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
