"""Miniature camera lens, 6 elements, 4.353 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.46826, -0.0011679, 0.0067555, -0.020528, -0.010195, -0.016852, 0.0063686, -0.0031363),
    2: (-34.168, -0.15616, 0.09873, -0.036429, -0.029954, 0.014145, 0.0034992, -0.0047623),
    3: (31.628, -0.15117, 0.16724, -0.053384, -0.015785, 0.021983, 0.021787, -0.016965),
    4: (6.4104, -0.025174, 0.089204, -0.058142, 0.0069578, -0.0046698, 0.073941, -0.044796),
    5: (0.0, -0.072616, -0.010291, -0.024327, -0.026957, 0.027675, -0.015265, 0.020431),
    6: (-9.3773, -0.072366, -0.013944, 0.0043033, 0.0034508, -0.013792, 0.0096527, -0.00086509),
    7: (-211.11, -0.11587, 0.071014, -0.014538, -0.00026597, 0.0024693, -0.0012608, 0.00017979),
    8: (1.3072, -0.12497, 0.060405, -0.00076357, -0.0020752, -0.00031928, 0.00010975, -2.8546e-06),
    9: (-14.537, -0.0658, 0.0066177, -0.00090556, -0.00099275, 0.00059083, -0.00018835, 2.3871e-05),
    10: (0.0, 0.023226, -0.032416, 0.0093208, -0.0015456, 0.00017113, -1.8182e-05, 2.3914e-07),
    11: (-1.9678, 0.019053, -0.016491, 0.005712, -0.00099629, 9.0792e-05, -3.991e-06, 1.0775e-07),
    12: (-18.85, 0.0041737, -0.0081335, 0.0026949, -0.00050724, 5.3022e-05, -2.6628e-06, 5.5989e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.733, 0.533, 1.5439),  # 1
    (6.715, 0.038, None),
    (8.479, 0.304, 1.6448),
    (3.598, 0.383, None),
    (16.032, 0.646, 1.5439),  # 5
    (-9.872, 0.26, None),
    (-7.194, 0.654, 1.6355),
    (-5.164, 0.204, None),
    (3.145, 0.375, 1.5352),
    (73.945, 0.802, None),  # 10
    (-1.207, 0.302, 1.902),
    (-3.438, 0.35, None),
    (INF, 0.21, 1.5168),
    (INF, 0.138, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10197774B1/embodiment-2")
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
