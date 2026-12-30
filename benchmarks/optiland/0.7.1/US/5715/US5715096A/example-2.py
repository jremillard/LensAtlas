"""Zoom lens, 5 elements, 29 to 96.5 mm, f/6 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (2.6, 12.63, 6.138),
    2: (9.742, 3.854, 37.637),
    3: (11.926, 1.864, 57.465),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, 1.5745e-05, 6.0466e-07, -3.0485e-08, 1.0428e-09, -1.1087e-11, -1.7958e-13, 5.738e-15, -4.2055e-17),
    6: (0.0, -8.6076e-05, 4.7961e-06, -8.3786e-07, 5.7272e-08, -2.2859e-09, 5.2964e-11, -6.6299e-13, 3.4526e-15),
    8: (0.0, 0.0002, -4.802e-06, 4.2657e-07, -1.6892e-08, 3.5594e-10, -3.6112e-12, 9.0546e-15, 6.626e-17),
    9: (-1.786022, 0.0, -1.3178e-06, 8.5244e-08, -2.373e-09, 3.3288e-11, -2.2401e-13, 4.6121e-16, 9.7368e-19),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (14.338, 3.8, 1.623),  # 1
        (-20.287, 1.03, 1.792),
        (31.066, 2.45, None),
        (INF, d4, None),
        (-7.303, 1.5, 1.569),  # 5
        (-10.175, 0.19, None),
        (33.384, 5.01, 1.51),
        (-12.075, d8, None),
        (-12.186, 1.242, 1.554),
        (129.406, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5715096A/example-2")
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
