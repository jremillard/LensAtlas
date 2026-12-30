"""Zoom lens, 8 elements, 29.042 to 106.286 mm, f/4.96 to 13.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.47, 6.451862),
    2: (5.5, 33.164682),
    3: (1.37, 83.809177),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -5.00484e-05, 1.91018e-06, -6.31226e-08, 7.71051e-10),
    8: (0.0, 1.65332e-05, 1.70742e-06, -4.49943e-08, 3.3159e-10),
    10: (-20.405, -1.70899e-06, 5.03253e-07, -5.57267e-11, 2.83563e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-19.192, 1.5, 1.804),  # 1
        (9.172, 4.7, 1.70154),
        (-1322.001, 0.2, None),
        (14.205, 1.5, 1.69895),
        (9.632, 3.74, 1.48749),  # 5
        (-630.252, 1.57, None),
        (24.336, 3.3, 1.58313),
        (-21.149, 1.0, None),
        (INF, d9, None),
        (-35.853, 1.9, 1.52542),  # 10
        (-39.426, 0.3, None),
        (-52.711, 2.2, 1.64769),
        (-25.938, 4.6, None),
        (-10.58, 1.5, 1.741),
        (-69.725, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6570716B2/example-3")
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
