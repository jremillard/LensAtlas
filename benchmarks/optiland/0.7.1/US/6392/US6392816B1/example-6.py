"""Zoom lens, 15 elements, 1 to 9.63 mm, f/2.88 to 3.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d18, d21, d28
    1: (0.14, 4.72, 0.39, 1.84, 0.83798),
    2: (3.62, 1.23, 1.6, 0.67, 0.799652),
    3: (4.61, 0.24, 0.99, 1.35, 0.722561),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (1.89132, -0.00244841, -0.0011389, 0.0),
    21: (3.90525, 0.00232979, -0.00275465, 0.00158455),
    23: (-4.28855, -0.00227812, 0.00285433, -0.0010579),
}  # fmt: skip


def rows(d5, d12, d18, d21, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (9.577, 0.24, 1.84666),  # 1
        (5.824, 0.88, 1.496999),
        (-40.229, 0.03, None),
        (5.091, 0.53, 1.696797),
        (13.913, d5, None),  # 5
        (12.196, 0.14, 1.834807),
        (1.351, 0.71, None),
        (-4.483, 0.11, 1.696797),
        (-45.304, 0.07, None),
        (2.021, 0.49, 1.84666),  # 10
        (15.081, 0.1, 1.834807),
        (2.51, d12, None),
        (INF, 0.31, None),
        (12.167, 0.3, 1.696797),
        (-4.54, 0.11, None),  # 15
        (4.381, 0.39, 1.603112),
        (-2.284, 0.08, 1.84666),
        (-6.018, d18, None),
        (-3.613, 0.27, 1.63636),
        (-1.51, 0.12, 1.583126),  # 20
        (6.511, d21, None),
        (3.442, 0.43, 1.6935),
        (-2.546, 0.03, None),
        (3.19, 0.43, 1.48749),
        (-3.189, 0.09, 1.761821),  # 25
        (2.753, 0.45, None),
        (INF, 0.41, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6392816B1/example-6")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
