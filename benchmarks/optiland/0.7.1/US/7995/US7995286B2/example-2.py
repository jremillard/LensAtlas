"""Zoom lens, 11 elements, 5.13 to 58.52 mm, f/3.6 to 5.78. Optiland 0.7.1.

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
    1: (0.8, 15.63, 5.42, 5.36),
    2: (3.01, 8.56, 6.85, 8.12),
    3: (14.28, 3.33, 10.4, 11.2),
    4: (23.12, 0.6, 19.06, 4.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.0, 0.0, -5.39028e-08, 8.28382e-10),
    7: (-1.93021, 0.00179188, 8.34873e-07, 7.24157e-08, 0.0),
    13: (-3.77479, 0.000158413, 4.53171e-07, -2.49737e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (48.335, 1.15, 1.84666),  # 1
        (27.09, 3.2, 1.48749),
        (-217.337, 0.2, None),
        (23.552, 2.3, 1.6968),
        (70.228, d5, None),  # 5
        (65.879, 1.0, 1.84862),
        (4.81, 3.13, None),
        (-11.695, 0.6, 1.804),
        (-79.58, 0.2, None),
        (17.486, 1.35, 1.94595),  # 10
        (-157.677, d11, None),
        (INF, -0.2, None),
        (10.042, 1.65, 1.76753),
        (-37.51, 2.5, None),
        (31.005, 0.6, 1.92286),  # 15
        (9.117, 0.52, None),
        (-34.472, 1.2, 1.48749),
        (-8.198, -0.1, None),
        (INF, d19, None),
        (12.715, 2.65, 1.48749),  # 20
        (-17.995, 0.6, 1.834),
        (-46.607, d22, None),
        (INF, 0.7, 1.51633),
        (INF, 1.09, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7995286B2/example-2")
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
