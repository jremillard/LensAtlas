"""Zoom lens, 17 elements, 7.26 to 74.749 mm, f/2.8 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d14, d17, d22, d25, d30
    1: (2.04129, 52.08359, 15.96754, 1.5, 7.96197, 4.69339),
    2: (12.03456, 23.80135, 11.83766, 4.35576, 7.07284, 6.85663),
    3: (30.357, 12.1512, 8.87742, 7.49811, 5.58079, 8.16658),
    4: (47.31707, 5.17137, 6.74717, 10.64193, 4.44519, 8.28861),
    5: (58.11117, 2.10989, 1.12789, 17.10388, 5.93947, 5.95167),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -2.3956e-05, 1.1363e-08, -2.9304e-11),
    18: (0.0, -1.931e-05, -5.6603e-09, -5.6829e-11),
    26: (0.0, -1.9084e-05, 8.1108e-09, 2.2527e-10),
}  # fmt: skip


def rows(d6, d14, d17, d22, d25, d30):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (82.4483, 2.6, 1.84666),  # 1
        (57.4502, 0.1, None),
        (57.9164, 7.1329, 1.497),
        (284.4315, 0.2, None),
        (69.2991, 5.3163, 1.60311),  # 5
        (400.4019, d6, None),
        (-1559.735, 1.5, 1.7725),
        (18.3563, 8.8487, None),
        (-51.0656, 1.3643, 1.7725),
        (89.9326, 0.2, 1.53508),  # 10
        (56.644, 2.9409, None),
        (-70.2481, 1.1135, 1.48749),
        (-351.6349, 3.8722, 1.84666),
        (-41.475, d14, None),
        (-21.7766, 1.0673, 1.6968),  # 15
        (-24.1145, 1.4225, None),
        (INF, d17, None),
        (21.1358, 5.4704, 1.497),
        (-79.1895, 0.1774, None),
        (47.1634, 1.141, 1.8044),  # 20
        (15.0512, 3.4835, 1.618),
        (-184.938, d22, None),
        (-74.7571, 0.9, 1.51633),
        (11.7718, 1.9155, 1.84666),
        (17.1123, d25, None),  # 25
        (37.8693, 3.4588, 1.497),
        (-21.7737, 0.15, None),
        (-131.6293, 3.7575, 1.618),
        (-12.5491, 1.0, 1.84666),
        (-38.2936, d30, None),  # 30
        (INF, 16.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.6, 1.54771),
        (INF, 1.0, None),
        (INF, 0.75, 1.51633),  # 35
        (INF, 1.24, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6594087B2/example-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
