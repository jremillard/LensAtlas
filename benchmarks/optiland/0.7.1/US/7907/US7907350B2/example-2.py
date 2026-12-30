"""Zoom lens, 13 elements, 6.5 to 30.4 mm, f/3.79 to 5.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d19, d22, d27
    1: (1.1077, 13.9645, 5.4092, 3.7129, 1.84496),
    2: (8.133, 6.9393, 2.3834, 6.7387, 1.845018),
    3: (13.5434, 1.5289, 4.2622, 4.8599, 1.84521),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (5.2256, -0.00012552, 0.0, 0.0, -3.3018e-10),
    8: (4.0851, -0.00012398, 9.3164e-07, -2.2853e-08, 0.0),
    16: (-23.1815, -0.00010446, 0.0, 0.0, 0.0),
    22: (11.2318, 0.00075016, 3.7635e-05, -2.5009e-06, 2.0404e-07),
}  # fmt: skip


def rows(d8, d13, d19, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (58.7063, 1.0, 1.84666),  # 1
        (10.9555, 2.2, None),
        (INF, 10.5, 1.804),
        (INF, 0.2, None),
        (30.0095, 2.6, 1.49782),  # 5
        (-17.9811, 0.1, None),
        (32.6887, 1.8, 1.7433),
        (-61.7001, d8, None),
        (65.6074, 0.9, 1.754999),
        (8.6545, 1.0, None),  # 10
        (-8.501, 0.9, 1.816),
        (10.1254, 1.6046, 1.84666),
        (-30.5218, d13, None),
        (INF, 0.2, None),
        (8.7161, 2.2, 1.58913),  # 15
        (-24.0449, 0.1, None),
        (8.5006, 3.5, 1.49782),
        (-7.2314, 0.9, 1.785896),
        (7.2248, d19, None),
        (10.4319, 0.9, 1.785896),  # 20
        (7.6858, 2.2, 1.49782),
        (-14.3042, d22, None),
        (-38.9384, 0.9, 1.755199),
        (8.2117, 2.3, 1.51633),
        (-25.035, 2.86, None),  # 25
        (INF, 1.65, 1.54437),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7907350B2/example-2")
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
