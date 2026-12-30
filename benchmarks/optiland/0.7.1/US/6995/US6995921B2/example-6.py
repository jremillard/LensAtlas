"""Zoom lens, 9 elements, 5.98 to 16.88 mm, f/2.62 to 4.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d15, d17, d19
    1: (18.638, 4.318, 4.528, 1.000648),
    2: (7.515, 8.821, 5.079, 1.00032),
    3: (1.879, 19.281, 3.094, 1.000498),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000319923, -7.49996e-06, 3.11483e-07, -1.90421e-08, 3.91258e-10, -2.01103e-12, -5.49008e-14, 3.1987e-16),
    9: (0.0, -9.62105e-05, -9.78873e-07, 1.62625e-08, -8.46903e-10, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.000162639, 2.90705e-05, -3.68616e-06, 2.00067e-07, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -1.57048e-05, 5.24326e-06, -2.3962e-07, 4.62003e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (39.911, 1.2, 1.7725),  # 1
        (9.332, 1.43, None),
        (14.88, 1.4, 1.8061),
        (7.003, 3.5, None),
        (14.03, 3.37, 1.72825),  # 5
        (-46.632, 1.0, 1.834),
        (77.937, d7, None),
        (INF, 1.0, None),
        (9.009, 1.92, 1.7725),
        (51.825, 1.69, None),  # 10
        (11.244, 1.05, 1.84666),
        (5.0, 2.68, 1.63854),
        (6.754, 0.46, None),
        (17.306, 1.56, 1.48749),
        (-40.559, d15, None),  # 15
        (22.283, 1.85, 1.58913),
        (-426.355, d17, None),
        (INF, 1.43, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995921B2/example-6")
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
