"""Zoom lens, 5 elements, 39.3 to 87.3 mm, f/3.6 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (17.5096, 8.997869),
    2: (8.6071, 29.689886),
    3: (2.7017, 60.379274),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.6861, -3.3482e-05, -1.9568e-07, -1.1318e-09, 6.4678e-12),
    8: (0.0, 4.6011e-05, -4.3037e-07, 7.8353e-09, -3.5679e-11),
    9: (0.0, 7.0743e-05, -1.8323e-07, 6.1425e-09, -1.5133e-11),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (28.553, 2.972, 1.49241),  # 1
        (23.1074, 4.124, None),
        (1807.4703, 13.117, 1.6825),
        (-10.3061, 1.5, 1.84666),
        (-16.9815, 1.02, None),  # 5
        (INF, d6, None),
        (-43.887, 3.7, 1.6398),
        (-15.7475, 2.98, None),
        (-12.6578, 1.4, 1.7865),
        (-436.8209, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5541773A/example-6")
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
