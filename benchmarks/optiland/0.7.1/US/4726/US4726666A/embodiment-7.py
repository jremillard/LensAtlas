"""Zoom lens for a 35 mm camera, 8 elements, 36.21 to 68 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (30.0, 38.29),
    2: (11.8, 47.09),
    3: (1.0, 56.9),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    13: (3.21652, -4.3973e-05, -3.1275e-06, -1.9183e-07, -8.4332e-09, 8.9591e-11, 9.3258e-11, 1.8792e-11, 0.0, 6.1837e-13),
    14: (-138.155, 2.0441e-05, 1.75005e-06, 1.7328e-07, 2.02538e-08, 2.807e-09, 4.2797e-10, 6.5876e-11, 0.0, 1.37214e-12),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (188.148, 1.5, 1.72342),  # 1
        (30.153, 2.7, None),
        (58.962, 1.4, 1.8061),
        (28.402, 4.0, None),
        (30.721, 3.5, 1.7847),  # 5
        (85.465, d6, None),
        (18.469, 4.3, 1.58913),
        (453.029, 2.4, None),
        (15.966, 3.0, 1.58913),
        (26.084, 1.3, None),  # 10
        (420.323, 2.5, 1.80518),
        (14.719, 2.8, None),
        (18.365, 2.7, 1.567),
        (-67.124, 0.4, None),
        (-205.437, 1.0, 1.56732),  # 15
        (41.245, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726666A/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
