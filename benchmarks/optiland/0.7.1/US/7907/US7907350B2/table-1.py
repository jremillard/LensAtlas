"""Zoom lens, 13 elements, 6.5 to 30.6 mm, f/3.74 to 5.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.33  # no value depends on it

POSITIONS = {  # d8, d13, d19, d22, d27
    1: (1.0357, 11.4002, 6.6537, 3.8073, 1.000306),
    2: (6.6328, 5.803, 2.6818, 7.7792, 1.00059),
    3: (10.9658, 1.47, 4.2525, 6.2085, 1.000887),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-8.6507, 4.888e-05, -5.4852e-07, 0.0),
    10: (5.8403, -0.0013781, -7.9843e-06, -9.5237e-06),
    16: (-12.6168, -0.00013988, 1.777e-06, 0.0),
    22: (-11.1342, -0.00017154, -6.0696e-07, 0.0),
}  # fmt: skip


def rows(d8, d13, d19, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (50.0, 1.0, 1.84666),  # 1
        (10.9, 2.1, None),
        (INF, 10.5, 1.804),
        (INF, 0.2, None),
        (18.955, 2.6, 1.49782),  # 5
        (-16.8287, 0.1, None),
        (24.7775, 1.8, 1.7433),
        (-616.4597, d8, None),
        (-20.9803, 0.9, 1.8208),
        (8.7929, 1.0, None),  # 10
        (-10.4372, 0.9, 1.816),
        (7.3865, 1.8, 1.84666),
        (-27.8034, d13, None),
        (INF, 0.2, None),
        (10.5499, 2.2, 1.589129),  # 15
        (-18.3608, 0.3, None),
        (8.7286, 3.4, 1.49782),
        (-9.0124, 0.9, 1.785896),
        (8.5239, d19, None),
        (9.3388, 0.9, 1.785896),  # 20
        (5.7878, 2.6, 1.49782),
        (-16.8053, d22, None),
        (72.238, 2.3, 1.51633),
        (-7.1765, 0.9, 1.755199),
        (227.3969, 4.39, None),  # 25
        (INF, 1.65, 1.54437),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7907350B2/table-1")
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
