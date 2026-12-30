"""Zoom lens, 17 elements, 18.54 to 194.9318 mm, f/3.6232 to 6.3201. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d13, d24, d32
    1: (1.5679, 27.3496, 9.1029, 42.79822),
    2: (24.5305, 11.1325, 3.0915, 76.7832),
    3: (47.0537, 1.9807, 1.2021, 99.70366),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.57783e-05, 3.47553e-07, -4.49279e-09, 3.46545e-11),
    9: (0.0, -4.37479e-05, 2.09462e-07, -2.47794e-09, 2.17697e-11),
    21: (0.0, 1.12892e-05, -2.03616e-08, 1.3939e-10, -7.50392e-13),
    25: (0.0, 1.0631e-05, -5.00666e-07, -3.57362e-09, 2.31277e-11),
    26: (0.0, 4.90997e-05, -4.91326e-07, -4.07391e-09, 2.72747e-11),
}  # fmt: skip


def rows(d5, d13, d24, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (93.7711, 1.2, 1.84666),  # 1
        (58.2256, 6.6, 1.497),
        (-464.853, 0.2, None),
        (48.7486, 4.4, 1.51742),
        (191.5, d5, None),  # 5
        (191.5, 1.1, 1.83481),
        (13.5213, 6.45, None),
        (-26.2868, 1.0, 1.535),
        (66.1801, 0.2, None),
        (54.6432, 4.2, 1.80518),  # 10
        (-22.6225, 0.45, None),
        (-19.2728, 0.7, 1.7725),
        (-238.9571, d13, None),
        (INF, 0.9, None),
        (31.9118, 3.5, 1.48749),  # 15
        (-34.524, 2.4976, None),
        (22.7369, 3.2, 1.48749),
        (-114.8993, 0.5, None),
        (-48.0417, 0.8, 1.84666),
        (1354.5969, 1.5068, None),  # 20
        (-42.8017, 0.2, 1.5146),
        (-41.7755, 0.7, 1.834),
        (18.1218, 3.0, 1.80518),
        (511.648, d24, None),
        (34.9797, 1.2, 1.535),  # 25
        (60.6849, 0.4, None),
        (45.8144, 5.4, 1.5168),
        (-22.7514, 0.2, None),
        (-50.7204, 0.8, 1.90366),
        (25.4079, 0.3, None),  # 30
        (29.9097, 4.5, 1.61293),
        (-42.6319, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9030754B2/table-16")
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
