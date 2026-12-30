"""Miniature camera lens, 4 elements, 4.76 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-5.35382, -0.0141346, -0.00470483, -0.00390833, 0.000547657, 0.0),
    3: (1.18247, 0.000528755, 0.000694128, -0.000881405, 1.0088e-05, 0.0),
    4: (20.0, -0.0161414, 0.0101202, -0.00027252, -0.000151, 0.0),
    5: (-2.64432, -0.00636371, 0.00719814, -0.00100402, 0.000160688, 0.0),
    6: (0.52335, 0.0280399, -0.0215421, 0.00752234, -0.00126765, 0.0),
    7: (-1.55942, -0.00415677, -0.00253439, 4.1343e-05, -9.9591e-05, 4.8514e-05),
    8: (-15.8949, -0.0313455, 0.00771821, -0.00119952, 0.000115066, -4.999e-06),
    9: (-4.63267, -0.0250502, 0.00482416, -0.000646363, 4.5685e-05, -1.354e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (5.194, 1.36, 1.6935),
    (-2.879, 0.08, None),
    (217.35, 0.48, 1.80518),
    (3.208, 0.86, None),  # 5
    (-2.757, 1.22, 1.53175),
    (-1.492, 0.05, None),
    (3.542, 1.1, 1.53175),
    (1.418, 1.0, None),
    (INF, 0.1, 1.5163),  # 10
    (INF, 0.6, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8315000B2/example-5")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
