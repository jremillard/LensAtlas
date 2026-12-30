"""Zoom lens, 11 elements, 3.41 to 134.48 mm, f/1.65 to 5.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.17  # no value depends on it

POSITIONS = {  # d7, d12, d15, d20, d26
    1: (0.52, 30.5, 9.06, 9.94, 1.176367),
    2: (23.56, 7.46, 3.3, 15.7, 1.178115),
    3: (29.32, 1.7, 17.61, 1.38, 1.171405),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.07355, -8.726e-05, 0.0, 0.0, 0.0),
    15: (722.6, -6.549e-05, 4.12e-07, 0.0, 0.0),
    16: (-1.294, -4.795e-05, 1.775e-07, 2.179e-09, -3.479e-11),
    17: (-34.32, 3.512e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d15, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (99.207, 1.7, 1.80518),  # 1
        (41.142, 5.45, 1.48749),
        (-325.945, 0.17, None),
        (43.541, 3.4, 1.48749),
        (298.33, 0.17, None),  # 5
        (26.891, 3.25, 1.60311),
        (65.488, d7, None),
        (50.09, 0.7, 2.0006),
        (5.971, 3.51, None),
        (-17.285, 0.6, 1.58313),  # 10
        (7.69, 2.8, 1.92286),
        (43.001, d12, None),
        (INF, 1.3, None),
        (22.573, 2.7, 1.58313),
        (215.489, d15, None),  # 15
        (15.337, 2.7, 1.58313),
        (-53.052, 0.33, None),
        (123.556, 0.6, 1.84666),
        (11.628, 3.6, 1.51742),
        (-15.274, d20, None),  # 20
        (INF, 0.3, 1.514),
        (INF, 1.51, None),
        (INF, 0.8, 1.544),
        (INF, 0.6, None),
        (INF, 0.75, 1.49),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7755845B2/example-1")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))
