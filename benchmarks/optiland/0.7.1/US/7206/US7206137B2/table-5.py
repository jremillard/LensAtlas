"""Zoom lens, 17 elements, 6 to 105 mm, f/2.88 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d21, d25
    1: (1.0, 47.42, 3.51, 3.67),
    2: (18.02, 17.76, 13.52, 6.29),
    3: (32.04, 1.32, 18.07, 4.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 2.49041e-05, 8.13758e-08, -4.49554e-09, 4.7361e-11, -1.67504e-13),
    14: (0.0, -6.65843e-05, 2.51873e-07, -5.29869e-08, 1.29513e-09, -1.31597e-11),
    20: (0.0, -0.00120828, -9.85746e-06, 3.88854e-07, -1.66592e-08, 0.0),
    21: (0.0, -0.00109887, 7.22544e-06, -6.77749e-08, 0.0, 0.0),
    26: (0.0, -0.000350821, -1.50755e-05, 0.0, 0.0, 0.0),
    27: (0.0, -0.000698374, -1.05709e-05, -2.24731e-07, 1.06287e-08, 4.53933e-16),
}  # fmt: skip


def rows(d6, d12, d21, d25):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (51.264, 2.0, 1.84666),  # 1
        (35.19, 0.01, 1.514),
        (35.19, 5.79, 1.497),
        (-919.485, 0.1, None),
        (33.618, 3.51, 1.668292),  # 5
        (76.757, d6, None),
        (76.34, 1.1, 1.8061),
        (8.868, 6.77, None),
        (-16.08, 1.0, 1.497),
        (15.767, 0.01, 1.514),  # 10
        (15.767, 3.24, 1.84666),
        (378.217, d12, None),
        (INF, 1.8, None),
        (9.091, 6.64, 1.58913),
        (-26.364, 0.01, 1.514),  # 15
        (-26.364, 2.4, 1.834224),
        (9.829, 1.0, None),
        (9.939, 2.5, 1.497),
        (-19.027, 3.52, None),
        (76.839, 2.47, 1.53048),  # 20
        (22.045, d21, None),
        (33.597, 2.73, 1.48749),
        (-13.067, 0.01, 1.514),
        (-13.067, 0.8, 1.765027),
        (-21.635, d25, None),  # 25
        (-17.903, 1.5, 1.53048),
        (-26.647, 1.0, None),
        (INF, 3.5, 1.51633),
        (INF, 1.0, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206137B2/table-5")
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
