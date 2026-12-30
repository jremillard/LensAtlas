"""Zoom lens, 18 elements, 16.5 to 48.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.83  # no value depends on it

POSITIONS = {  # d5, d13, d19, d25, d28, d30, d33
    1: (1.2, 16.46, 0.5, 5.05, 1.73, 6.45, 18.21),
    2: (13.66, 5.85, 3.27, 2.28, 2.1, 6.08, 26.57),
    3: (27.34, 1.55, 4.23, 1.31, 1.52, 6.66, 33.52),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 1.5544e-05, -3.5613e-08, 0.0),
    18: (0.0, -2.0639e-05, -9.4724e-09, 0.0),
    26: (0.0, -3.1874e-05, -3.7854e-09, 7.1642e-11),
    33: (0.0, -2.1129e-07, -3.1543e-08, 1.1934e-10),
}  # fmt: skip


def rows(d5, d13, d19, d25, d28, d30, d33):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (500.0, 2.0, 1.8467),  # 1
        (84.537, 6.83, 1.7292),
        (-743.1354, 0.15, None),
        (42.9256, 5.79, 1.7725),
        (90.3614, d5, None),  # 5
        (66.0743, 1.9, 1.8047),
        (11.5889, 7.32, None),
        (-22.0046, 1.2, 1.881),
        (70.5094, 0.17, None),
        (37.0293, 5.49, 1.8052),  # 10
        (-18.6056, 0.39, None),
        (-16.5592, 1.2, 1.8348),
        (-40.0, d13, None),
        (INF, 0.64, None),
        (31.1524, 6.35, 1.4875),  # 15
        (-22.6907, 1.2, 1.7552),
        (105.8132, 0.16, None),
        (40.3169, 5.53, 1.8047),
        (-28.1621, d19, None),
        (-98.7094, 1.0, 1.6968),  # 20
        (25.0614, 0.39, None),
        (22.3678, 1.83, 1.8467),
        (32.584, 0.5, None),
        (23.0, 1.82, 1.4875),
        (33.6174, d25, None),  # 25
        (30.8317, 1.5, 1.6838),
        (16.8556, 7.74, 1.497),
        (-24.5697, d28, None),
        (80.0438, 1.3, 1.8348),
        (22.4577, d30, None),  # 30
        (39.7121, 4.18, 1.497),
        (-50.3503, 1.5, 1.6838),
        (-271.4531, d33, None),
        (INF, 2.0, 1.5168),
        (INF, 1.0, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9250421B2/table-6")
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
