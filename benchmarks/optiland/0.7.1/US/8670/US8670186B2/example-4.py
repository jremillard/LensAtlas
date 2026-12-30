"""Zoom lens, 13 elements, 4.81 to 102.22 mm, f/1.66 to 3.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d19, d25
    1: (0.65, 25.04, 8.47, 10.41),
    2: (24.49, 1.2, 14.46, 4.41),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    13: (0.259048, -0.0054323387, 0.018458669, -0.083800156, 0.22884078, -0.40828552, 0.50957713, -0.46399401, 0.31667363, -0.1648069, 0.066048569, -0.020454941, 0.0048821794, -0.00088938937, 0.00012134201, -1.1997289e-05, 8.1144363e-07, -3.3572686e-08, 6.40642e-10),
    14: (0.1819002, -0.0038851571, 0.00048333654, 2.5146645e-05, -7.7664992e-06, -2.0432233e-06, -3.4832048e-07, -2.5233303e-08, 2.4372757e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    17: (0.0121809, 6.8931245e-05, 0.00011744637, -7.8144425e-06, -3.1884284e-07, 6.5799076e-07, -3.4687244e-08, -1.4287516e-08, 1.3837675e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d25):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (57.5056, 1.3, 1.84666),  # 1
        (32.5, 5.48, 1.497),
        (221.3402, 0.1, None),
        (36.9662, 3.95, 1.497),
        (179.0131, 0.1, None),  # 5
        (28.8416, 3.37, 1.72916),
        (68.129, d7, None),
        (80.7417, 0.6, 1.883),
        (5.9188, 2.8, None),
        (-110.9857, 0.61, 1.90366),  # 10
        (8.2605, 3.05, 1.92286),
        (233.2473, 0.1, None),
        (31.6059, 1.1, 1.53389),
        (30.7974, d14, None),
        (INF, 1.4, None),  # 15
        (9.7666, 3.0, 1.77377),
        (49.3791, 0.7, None),
        (9.4061, 0.6, 1.92286),
        (6.8129, d19, None),
        (23.4397, 2.4, 1.51633),  # 20
        (-24.0, 0.73, None),
        (-9.95, 0.55, 1.92286),
        (-14.6, 0.1, None),
        (INF, 1.8, 1.62299),
        (-14.319, d25, None),  # 25
        (INF, 1.7, 1.5168),
        (INF, 0.77, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8670186B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
