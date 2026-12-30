"""Zoom lens, 6 elements, 5.8 to 22.2 mm, f/2.87 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d11
    1: (16.92, 1.3),
    2: (6.58, 5.58),
    3: (1.5, 13.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000586177, 3.49915e-05, -8.92496e-07, 7.70146e-09),
    2: (0.0, -0.0011673, 2.84379e-05, -5.33001e-07, -2.27002e-08),
    6: (-0.283, -0.000135309, -1.18513e-05, 1.57049e-06, 0.0),
    9: (4.195, 0.00117101, 1.48471e-05, 2.11731e-06, 8.03233e-07),
    10: (-0.255, -0.00026611, -2.67356e-05, -7.26593e-07, -1.73717e-08),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-64.383, 0.7, 1.883),  # 1
        (5.89, 1.56, None),
        (11.638, 1.65, 2.00069),
        (57.232, d4, None),
        (INF, 0.0, None),  # 5
        (4.463, 2.4, 1.51633),
        (11.223, 0.67, 1.90366),
        (4.087, 2.15, 1.62263),
        (-24.552, 6.58, None),
        (-4.325, 1.0, 1.497),  # 10
        (-7.022, d11, None),
        (INF, 0.5, 1.53996),
        (INF, 0.5, None),
        (INF, 0.49, 1.51633),
        (INF, 0.58, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7576924B2/example-3")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
print(json.dumps(out))
