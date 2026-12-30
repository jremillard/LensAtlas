"""Zoom lens, 20 elements, 1 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -0.000627, -1.815e-05, 3.07e-06, -1.531e-07),
    33: (0.0, 0.0001307, -4.9e-05, 1.077e-05, -2.187e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (135.0548, 1.6367, 1.58913),  # 1
    (21.9858, 6.3098, None),
    (87.9983, 2.7379, 1.65844),
    (-151.9657, 0.2842, None),
    (54.8202, 1.069, 1.6968),  # 5
    (27.0625, 6.3819, None),
    (55.0902, 2.92, 1.48749),
    (-47.7401, 0.3016, None),
    (22.1424, 0.9025, 1.84666),
    (15.9194, 5.1095, 1.4565),  # 10
    (-22.6561, 0.6837, 1.5168),
    (-124.6613, 0.3247, None),
    (15.9313, 2.3449, 1.48749),
    (-183.81, 0.5368, None),
    (91.4222, 0.2735, 1.883),  # 15
    (3.6956, 1.0809, None),
    (-4.6904, 0.9454, 1.7725),
    (3.3394, 1.6882, 1.84666),
    (45.5199, 14.8645, None),
    (INF, 0.6047, None),  # 20
    (11.1968, 1.3505, 1.58913),
    (-10.4032, 0.2665, None),
    (11.0257, 0.5414, 1.84666),
    (5.2712, 1.3392, 1.58913),
    (-13.1584, 0.4727, None),  # 25
    (-12.2901, 0.484, 1.8042),
    (11.4654, 0.6227, None),
    (-14.1912, 1.4856, 1.64769),
    (4.9588, 1.4856, 1.84666),
    (165.9091, 6.8242, None),  # 30
    (13.0236, 1.5531, 1.48749),
    (-8.8958, 0.3449, None),
    (5.1931, 2.049, 1.58913),
    (-4.9541, 0.702, 1.84666),
    (-146.0034, 1.28, None),  # 35
    (INF, 1.6731, 1.5168),
    (INF, 0.804814, None),  # 37
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623299B2/embodiment-3")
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
