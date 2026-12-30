"""Zoom lens, 17 elements, 19.057 to 269.059 mm, f/3.59 to 6.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.95  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d27, d30
    1: (2.158, 32.521, 1.576, 6.386, 1.943, 31.822878),
    2: (35.844, 8.612, 4.928, 3.034, 7.494, 53.449851),
    3: (73.729, 1.313, 5.6, 2.362, 1.976, 87.143204),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, 1.6341e-06, 2.943e-07, -3.5204e-09, 3.7147e-11, -7.148e-14),
    15: (0.0, 2.8177e-05, 2.6988e-07, -2.2911e-09, 2.3974e-11, 0.0),
    22: (0.0, -8.3087e-06, 1.3547e-08, -8.2567e-10, 5.4411e-12, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d22, d27, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (120.998, 1.576, 1.84666),  # 1
        (82.224, 8.852, 1.48749),
        (-1107.516, 0.131, None),
        (71.484, 6.658, 1.497),
        (254.724, d5, None),  # 5
        (64.68, 1.182, 1.8042),
        (15.804, 8.544, None),
        (-36.258, 1.182, 1.8042),
        (80.644, 0.131, None),
        (33.853, 5.397, 1.84666),  # 10
        (-44.723, 2.089, None),
        (-25.481, 1.182, 1.7725),
        (-802.816, d13, None),
        (23.331, 3.459, 1.58313),
        (513.593, 2.341, None),  # 15
        (INF, 2.869, None),
        (68.825, 1.182, 1.84666),
        (22.104, 5.658, 1.497),
        (-28.02, d19, None),
        (-119.82, 1.182, 1.7725),  # 20
        (14.104, 3.672, 1.68893),
        (58.156, d22, None),
        (233.021, 2.813, 1.72342),
        (-36.83, 0.411, None),
        (22.636, 5.107, 1.48749),  # 25
        (-33.43, 1.313, 1.84666),
        (-548.732, d27, None),
        (262.814, 2.006, 1.80518),
        (-55.224, 1.182, 1.7725),
        (30.964, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11150450B2/example-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
