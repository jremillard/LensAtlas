"""Zoom lens, 14 elements, 1 to 10.921 mm, f/1.85 to 3.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d25
    1: (0.133, 3.928, 0.987, 0.206, 0.153687),
    2: (3.077, 0.984, 0.296, 0.897, 0.151521),
    3: (3.827, 0.234, 0.783, 0.41, 0.153789),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 0.002902, 0.01274, 0.0),
    12: (0.0, -0.008466, 0.001204, -0.001328),
    13: (0.0, 0.007066, 0.001354, -0.001378),
    16: (0.0, 0.01218, -0.002265, 0.0),
    20: (0.0, -0.006474, 0.004137, 0.003286),
    21: (0.0, -0.01442, -0.001006, 0.003559),
}  # fmt: skip


def rows(d5, d10, d13, d16, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (23.136, 0.171, 1.847),  # 1
        (4.899, 0.604, 1.697),
        (-23.81, 0.029, None),
        (4.772, 0.37, 1.883),
        (16.287, d5, None),  # 5
        (16.287, 0.114, 1.851),
        (1.607, 0.374, None),
        (-1.958, 0.095, 1.806),
        (1.539, 0.32, 1.923),
        (-36.839, d10, None),  # 10
        (INF, 0.301, None),
        (3.271, 0.414, 1.583),
        (-6.445, d13, None),
        (2.464, 0.1, 1.923),
        (1.589, 0.514, 1.592),  # 15
        (-4.282, d16, None),
        (-19.482, 0.286, 1.946),
        (-1.826, 0.095, 1.847),
        (5.952, 0.133, 1.851),
        (1.901, 0.762, None),  # 20
        (3.562, 0.571, 1.694),
        (-2.229, 0.105, 1.847),
        (-3.586, 1.299, None),
        (INF, 0.313, 1.517),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7986458B2/embodiment-2")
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
