"""Zoom lens, 11 elements, 5.13 to 58.77 mm, f/3.5 to 5.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22
    1: (0.85, 20.7, 4.9, 4.99),
    2: (3.76, 14.42, 4.52, 7.28),
    3: (22.32, 2.39, 7.21, 14.03),
    4: (25.56, 1.49, 17.18, 9.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.0210117, -0.000388986, -6.43941e-06, 4.92457e-07, -2.84254e-08),
    14: (-9.71597, 6.29353e-05, 4.07868e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (43.334, 1.1, 1.84666),  # 1
        (27.386, 2.82, 1.497),
        (184.015, 0.2, None),
        (28.593, 2.25, 1.6968),
        (129.921, d5, None),  # 5
        (596.413, 0.8, 1.83481),
        (6.794, 3.15, None),
        (-19.052, 0.65, 1.6968),
        (27.361, 0.92, None),
        (16.564, 1.26, 1.94595),  # 10
        (78.364, d11, None),
        (INF, 1.1, None),
        (6.249, 2.6, 1.55332),
        (-20.019, 1.32, None),
        (22.644, 0.7, 1.8061),  # 15
        (5.457, 0.41, None),
        (8.162, 2.2, 1.48749),
        (35.34, 0.6, None),
        (INF, d19, None),
        (18.057, 2.35, 1.65844),  # 20
        (-23.293, 0.8, 1.84666),
        (-241.242, d22, None),
        (INF, 0.8, 1.51633),
        (INF, 1.0, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8488251B2/example-2")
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
print(json.dumps(out))
