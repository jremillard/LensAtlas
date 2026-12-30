"""Miniature camera lens, 6 elements, 6.01 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.47409

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0128, -0.0042771, 0.00067005, -0.0017972, -0.00049676, 0.0010327, -0.00050537, 0.00010112),
    2: (28.2052, -0.044532, 0.088372, -0.053183, 0.026292, -0.024014, 0.014341, -0.0030225),
    3: (-0.8906, -0.064023, 0.052474, 0.098176, -0.12527, 0.02874, 0.013952, -0.0051128),
    4: (-0.4055, -0.010893, -0.027712, 0.2395, -0.16416, 0.082946, -0.10746, 0.048676),
    6: (-0.8131, -0.04795, -0.047074, 0.36933, -0.16422, 0.027706, -0.074303, 0.050518),
    7: (0.0436, -0.071681, -0.081709, 0.55915, -0.74262, 0.94013, -0.67673, 0.20485),
    8: (-120.0, -0.022289, -0.033219, -0.036214, 0.26429, -0.35151, 0.24553, -0.075746),
    9: (4.0811, -0.015406, -0.046694, 0.0094698, 0.062252, -0.075044, 0.044565, -0.011055),
    10: (3.1885, -0.0086695, -0.23749, 0.078421, 0.1838, -0.31919, 0.20201, -0.04419),
    11: (18.931, 0.059361, -0.25641, 0.26237, -0.16157, 0.067066, -0.015827, 0.0015377),
    12: (-6.3532, 0.026913, -0.061903, 0.026288, 0.00055704, -0.0024874, 0.00055136, -3.9537e-05),
    13: (64.052, -0.015519, -0.032981, 0.015624, -0.0015069, -0.00022411, 4.1485e-05, -1.5937e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.6684, 0.8226, 1.55),  # 1
    (46.6829, 0.03, None),
    (6.3639, 0.21, 1.67),
    (2.1238, 0.2843, None),
    (INF, 0.0353, None),  # 5
    (2.488, 0.21, 1.55),
    (2.3189, 0.3879, None),
    (18.9952, 0.3351, 1.65),
    (-8.1678, 0.8652, None),
    (-3.0219, 0.21, 1.55),  # 10
    (-6.8065, 1.0093, None),
    (-3.4201, 0.1352, 1.55),
    (-18.1015, 0.6322, None),
    (INF, 0.21, 1.52),
    (INF, 0.1229, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11644649B2/table-11")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=23.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
