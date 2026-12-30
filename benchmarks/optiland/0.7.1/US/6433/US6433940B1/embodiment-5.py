"""Zoom lens, 11 elements, 39.299 to 174.702 mm, f/4.97 to 13.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d20
    1: (3.6983, 12.35587, 8.27239),
    2: (12.5703, 5.79424, 30.81038),
    3: (20.386, 1.0058, 77.78114),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.0859, 7.1654e-05, 2.9034e-07, 2.2409e-09, -1.9366e-10),
    14: (-3.2629, 3.8379e-05, 7.9877e-08, -1.1213e-09, 0.0),
}  # fmt: skip


def rows(d4, d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-36.1261, 1.2, 1.84666),  # 1
        (-54.4475, 0.2, None),
        (25.5172, 2.45, 1.497),
        (-133.2284, d4, None),
        (INF, 2.0, None),  # 5
        (-16.9532, 1.0, 1.7725),
        (8.7541, 3.35, 1.69895),
        (-73.0913, 0.2, None),
        (28.8312, 3.12, 1.58913),
        (-19.3441, 0.71, None),  # 10
        (-26.5172, 1.0, 1.80518),
        (26.5172, 3.63, 1.6968),
        (-14.7051, d13, None),
        (-38.0113, 0.25, 1.50573),
        (-47.4953, 1.3, 1.7725),  # 15
        (47.4953, 0.1, None),
        (33.393, 3.56, 1.80518),
        (-194.3824, 4.56, None),
        (-14.6522, 1.5, 1.6968),
        (-493.1845, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433940B1/embodiment-5")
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
