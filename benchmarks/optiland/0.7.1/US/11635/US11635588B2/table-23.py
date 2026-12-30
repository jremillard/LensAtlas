"""Miniature camera lens, 6 elements, 4.9 mm, f/1.91. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0141, 0.0022309, -0.016943, 0.071951, -0.18458, 0.29568, -0.29503, 0.17613, -0.057378, 0.0076668),
    2: (0.0, -0.033377, 0.015683, -0.091109, 0.26516, -0.49601, 0.58082, -0.41119, 0.16059, -0.026535),
    3: (-69.4956, -0.055499, 0.050121, -0.055728, 0.24456, -0.6402, 0.95468, -0.81056, 0.36844, -0.069415),
    4: (-2.9025, -0.02924, 0.11883, -0.27628, 0.83712, -1.5677, 1.7855, -1.1168, 0.29715, 0.0090688),
    5: (4.2878, -0.048712, -0.030931, 0.15783, -0.6775, 1.6167, -2.4737, 2.3945, -1.3555, 0.34652),
    6: (1.0947, -0.042411, -0.0083271, 0.054335, -0.35478, 0.90995, -1.3935, 1.2723, -0.64375, 0.14007),
    7: (99.0, -0.034651, -0.55043, 2.0625, -4.9801, 7.746, -7.7174, 4.7711, -1.6721, 0.25344),
    8: (99.0, -0.0067913, -0.37852, 0.85278, -1.2047, 1.086, -0.5965, 0.19216, -0.033276, 0.0023751),
    9: (-98.9996, 0.13945, -0.29658, 0.34347, -0.30239, 0.17611, -0.063712, 0.013727, -0.0016093, 7.8838e-05),
    10: (-99.0, 0.061062, -0.085415, 0.063914, -0.044658, 0.021502, -0.0063226, 0.0010945, -0.0001033, 4.1243e-06),
    11: (-0.9783, -0.26708, 0.14398, -0.067888, 0.023894, -0.0054365, 0.00077328, -6.6889e-05, 3.2432e-06, -6.8172e-08),
    12: (-1.0037, -0.27445, 0.17571, -0.094854, 0.03503, -0.0083561, 0.0012573, -0.0001148, 5.7968e-06, -1.2408e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.5926, 0.8458, 1.55),  # 1
    (4.891, 0.1361, None),
    (14.5993, 0.25, 1.67),
    (4.567, 0.1868, None),
    (5.0801, 0.31, 1.55),  # 5
    (8.3078, 0.3372, None),
    (449.6183, 0.2768, 1.65),
    (500.0, 0.4942, None),
    (-1621.8226, 0.5661, 1.67),
    (795.1617, 0.1779, None),  # 10
    (2.845, 0.6647, 1.64),
    (1.5933, 0.4263, None),
    (INF, 0.21, 1.52),
    (INF, 0.421, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11635588B2/table-23")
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
