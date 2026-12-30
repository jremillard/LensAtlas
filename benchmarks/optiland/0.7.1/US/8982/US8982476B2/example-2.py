"""Zoom lens, 14 elements, 12.03 to 23.66 mm, f/4 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.6  # no value depends on it

POSITIONS = {  # d8, d22, d24, d26
    1: (18.54, 1.49, 9.38, 10.99),
    2: (9.7, 1.44, 9.43, 17.95),
    3: (3.5, 1.64, 9.22, 26.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.95172, 0.00012862, 2.0642e-07, 7.948e-09, -3.1156e-11),
    26: (0.0, -2.3175e-06, -8.8498e-08, 6.6362e-10, -2.5916e-12),
}  # fmt: skip


def rows(d8, d22, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (24.756, 1.5, 1.883),  # 1
        (13.493, 3.34, None),
        (15.534, 1.8, 1.58313),
        (7.468, 9.77, None),
        (-31.87, 1.2, 1.58913),  # 5
        (33.804, 0.15, None),
        (23.445, 3.93, 1.738),
        (-102.949, d8, None),
        (-88.715, 1.43, 1.7725),
        (-34.817, 3.57, None),  # 10
        (INF, 1.91, None),
        (16.496, 4.12, 1.59551),
        (-12.959, 0.8, 1.834),
        (24.029, 1.59, None),
        (14.291, 4.62, 1.497),  # 15
        (-24.473, 0.15, None),
        (35.328, 0.8, 1.883),
        (10.947, 3.83, 1.56384),
        (-48.946, 0.13, None),
        (63.696, 5.4, 1.60342),  # 20
        (-8.216, 0.8, 1.883),
        (-46.523, d22, None),
        (29.911, 0.7, 1.91082),
        (16.324, d24, None),
        (62.139, 2.85, 1.58313),  # 25
        (93.393, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8982476B2/example-2")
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
