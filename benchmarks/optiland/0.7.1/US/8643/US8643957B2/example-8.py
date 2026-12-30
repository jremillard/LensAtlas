"""Miniature camera lens, 6 elements, 2.93 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.5336, 0.01952, 0.25589, -0.56127, 0.25586, 0.95445, -1.181),
    2: (-4.6083, -0.01255, 0.073103, 0.32193, -1.6686, 0.66948, -0.34243),
    4: (-1.0, -0.28065, 0.4785, -0.94055, 0.090758, 0.014432, -1.9141),
    5: (-1.0, -0.3373, 0.41201, -0.34226, -0.71483, 0.69966, 0.11117),
    6: (-15.15, -0.15631, 0.041877, 0.034525, -0.23656, -0.1091, 0.20917),
    7: (2.9331, -0.088692, -0.12953, 0.015957, -0.02702, -0.0027703, -0.020349),
    8: (-1.2683, 0.31178, -0.9029, 1.1143, -0.94017, 0.60474, -0.17233),
    9: (-2.1661, 0.10863, -0.29035, 0.3252, -0.24287, 0.13275, -0.030624),
    10: (-0.23974, -0.1668, 0.15292, -0.094849, 0.014866, 0.00032152, -0.00036862),
    11: (-5.1472, -0.040952, -0.017583, 0.10138, -0.086289, 0.026164, -0.0024934),
    12: (1.0, -0.14364, 0.037535, -0.0059256, 0.00059978, 0.00019036, -3.5082e-05),
    13: (-5.6737, -0.067809, 0.021287, -0.0062916, 0.0011497, -0.00012007, 5.1067e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.935, 0.408, 1.544),  # 1
    (4.549, 0.079, None),
    (INF, 0.032, None),
    (3.599, 0.24, 1.64),
    (2.482, 0.143, None),  # 5
    (4.233, 0.541, 1.544),
    (-3.117, 0.359, None),
    (-0.772, 0.244, 1.64),
    (-1.392, 0.05, None),
    (3.172, 0.944, 1.544),  # 10
    (-0.831, 0.134, None),
    (-100.0, 0.35, 1.544),
    (0.71, 0.5, None),
    (INF, 0.3, 1.517),
    (INF, 0.212, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8643957B2/example-8")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
