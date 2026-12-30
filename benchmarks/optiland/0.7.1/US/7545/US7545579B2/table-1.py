"""Zoom lens, 15 elements, 14.74 to 78.21 mm, f/2.87 to 5.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.74  # no value depends on it

POSITIONS = {  # d5, d14, d19, d22, d24, d28
    1: (1.0, 29.974, 7.455, 3.896, 5.05, 5.0),
    2: (15.734, 8.438, 6.598, 3.955, 6.514, 17.557),
    3: (50.015, 1.0, 9.852, 1.5, 7.518, 30.785),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.492e-05, -2.805e-08, 4.172e-11, -3.731e-14),
    15: (0.0, -2.686e-05, -4.953e-08, 2.916e-10, -8.762e-13),
    16: (0.0, 1.538e-05, -2.549e-08, 2.661e-10, 0.0),
    23: (0.0, 7.124e-05, -2.204e-07, 1.241e-09, 4.679e-13),
    27: (0.0, -9.611e-05, 5.149e-07, -2.641e-09, 6.244e-12),
}  # fmt: skip


def rows(d5, d14, d19, d22, d24, d28):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (500.0, 1.8, 1.8467),  # 1
        (101.447, 5.091, 1.7725),
        (1900.437, 0.2, None),
        (75.849, 4.843, 1.835),
        (236.882, d5, None),  # 5
        (688.988, 0.2, 1.5273),
        (125.517, 1.6, 1.835),
        (16.547, 8.068, None),
        (-75.218, 1.1, 1.835),
        (35.72, 1.206, None),  # 10
        (37.867, 4.619, 1.8467),
        (-62.091, 1.282, None),
        (-38.0, 1.1, 1.835),
        (-60.969, d14, None),
        (17.363, 4.662, 1.5831),  # 15
        (-44.488, 2.5, None),
        (INF, 3.0, None),
        (29.129, 1.2, 1.9229),
        (15.23, d19, None),
        (24.413, 5.336, 1.497),  # 20
        (-13.54, 0.9, 1.834),
        (-21.8, d22, None),
        (-34.509, 2.0, 1.8061),
        (-44.727, d24, None),
        (-13.904, 1.0, 1.834),  # 25
        (-128.527, 0.1, None),
        (23.31, 3.031, 1.8467),
        (-1000.0, d28, None),
        (INF, 2.82, 1.5168),
        (INF, 1.0, None),  # 30
        (INF, 0.5, 1.5567),
        (INF, 1.0, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7545579B2/table-1")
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
