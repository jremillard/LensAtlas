"""Zoom lens, 8 elements, 38.7916 to 110.5176 mm, f/4.3 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d11, d15
    1: (2.1349, 5.2744, 15.6977, 12.9903),
    2: (8.7907, 3.3907, 7.5349, 34.6862),
    3: (16.3256, 1.507, 1.8837, 56.0412),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -4.8655e-05, -2.0207e-08, 4.015e-09, 7.463e-11),
    12: (0.0, 1.9859e-05, 3.9188e-08, -1.5654e-10, 3.2889e-12),
}  # fmt: skip


def rows(d3, d7, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (29.591, 3.893, 1.5186),  # 1
        (-62.5551, 1.381, 1.86074),
        (-162.4925, d3, None),
        (-28.7757, 1.256, 1.7481),
        (14.0174, 0.879, None),  # 5
        (16.0209, 1.884, 1.86074),
        (49.6705, d7, None),
        (INF, 2.512, None),
        (27.8714, 4.019, 1.5186),
        (-7.9972, 1.507, 1.86074),  # 10
        (-11.8807, d11, None),
        (-78.0978, 2.888, 1.80518),
        (-26.5921, 3.712, None),
        (-14.1721, 1.507, 1.77279),
        (165.6024, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6031669A/numerical-example-2")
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
