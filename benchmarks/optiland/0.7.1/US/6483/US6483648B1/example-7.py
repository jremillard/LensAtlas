"""Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.81 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d11, d14, d16, d21
    1: (1.2, 23.4, 2.547, 21.178, 32.153129),
    2: (21.539, 8.505, 11.478, 14.365, 44.634333),
    3: (33.781, 1.122, 38.777, 1.9, 42.877517),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.7938e-05, -3.233e-08, 1.9137e-10, 0.0),
    8: (0.0, -3.5625e-05, -1.4933e-07, -7.6603e-10, 1.1474e-11),
    13: (0.0, -2.7661e-05, -4.5255e-08, 3.6206e-10, -3.3238e-12),
    20: (0.0, 5.8681e-06, -1.8134e-08, 3.3269e-11, 1.7867e-14),
    21: (0.0, 1.9918e-05, -2.1955e-08, 2.9455e-11, 0.0),
}  # fmt: skip


def rows(d5, d11, d14, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (89.102, 1.5, 1.84666),  # 1
        (47.111, 8.6, 1.60311),
        (-447.391, 0.968, None),
        (38.258, 5.0, 1.497),
        (149.662, d5, None),  # 5
        (-310.882, 0.85, 1.7725),
        (16.872, 6.042, None),
        (-26.266, 0.85, 1.801),
        (28.453, 5.678, 1.84666),
        (-13.008, 0.85, 1.801),  # 10
        (134.521, d11, None),
        (INF, 0.85, None),
        (20.478, 3.75, 1.497),
        (-28.953, d14, None),
        (-50.5, 0.85, 1.755),  # 15
        (150.427, d16, None),
        (32.214, 6.185, 1.48749),
        (-27.079, 0.7, 1.76182),
        (-174.172, 1.495, None),
        (46.901, 3.139, 1.603),  # 20
        (-100.331, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6483648B1/example-7")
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
