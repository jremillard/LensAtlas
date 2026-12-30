"""Zoom lens, 11 elements, 9.54 to 27.99 mm, f/2.07 to 2.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.48  # no value depends on it

POSITIONS = {  # d6, d12, d13, d17, d22, d27
    1: (1.0365, 18.4313, 4.598, 1.5381, 12.2409, 0.9976133),
    2: (9.5551, 10.0496, 2.8515, 2.1864, 14.5442, 0.9972018),
    3: (16.3421, 5.2305, 0.9711, 2.3168, 15.8056, 0.9925335),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 3.72514e-05, -1.2301e-07, 1.00234e-10, -5.04667e-14),
    14: (-0.55584, -2.90823e-05, 2.06079e-07, -3.83163e-09, 1.7196e-11),
}  # fmt: skip


def rows(d6, d12, d13, d17, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (53.6051, 2.0, 1.72825),  # 1
        (29.5202, 2.474, None),
        (30.6986, 7.9296, 1.48749),
        (-151.2076, 0.3, None),
        (23.0776, 4.2147, 1.48749),  # 5
        (53.5565, d6, None),
        (122.9534, 1.2, 1.741),
        (9.2118, 7.0697, None),
        (-16.2954, 1.1, 1.62299),
        (72.0218, 0.15, None),  # 10
        (35.5144, 2.5944, 1.84666),
        (-65.9904, d12, None),
        (INF, d13, None),
        (12.3071, 2.7945, 1.48749),
        (-1098.3117, 8.4624, None),  # 15
        (35.9276, 0.8, 1.76182),
        (12.6255, d17, None),
        (51.4623, 2.1957, 1.48749),
        (-29.7927, 0.15, None),
        (15.1018, 3.6681, 1.7725),  # 20
        (-49.8781, 2.9257, 1.84666),
        (64.2107, d22, None),
        (INF, 0.3888, 1.51633),
        (INF, 0.8748, 1.54771),
        (INF, 0.3888, None),  # 25
        (INF, 0.3645, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6661458B1/example-1")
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
