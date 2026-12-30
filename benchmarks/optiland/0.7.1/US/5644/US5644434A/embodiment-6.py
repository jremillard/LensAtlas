"""Zoom lens, 6 elements, 25.5 to 48.6 mm, f/3.62 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (16.5, 9.27, 11.462867),
    2: (7.0, 5.168, 24.151331),
    3: (2.5, 3.998, 30.725687),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    4: (0.0, 0.0, -5.8622e-06, 0.0, 5.5777e-08, 0.0, -7.8973e-10, 0.0, 2.364e-12, 0.0, 0.0),
    5: (0.0, 0.0, -0.0005988, 0.0, -4.0485e-06, 0.0, -4.3447e-08, 0.0, -3.1201e-10, 0.0, 0.0),
    6: (0.0, 0.0, -0.00045665, 0.0, -1.0128e-06, 0.0, 4.2417e-08, 0.0, 3.6281e-10, 0.0, 0.0),
    9: (0.0, 7.0892e-05, 6.0642e-05, -1.8549e-06, -1.2151e-07, -5.9251e-08, 5.4404e-08, -7.1229e-09, 1.5165e-10, 2.5685e-14, 3.9647e-12),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-549.094, 0.889, 1.6935),  # 1
        (15.252, 1.005, None),
        (16.318, 5.0, 1.807),
        (40.091, d4, None),
        (33.286, 2.505, 1.84666),  # 5
        (19.28, 0.557, None),
        (29.681, 3.74, 1.48749),
        (-9.138, d8, None),
        (-83.576, 2.976, 1.54072),
        (-22.287, 4.065, None),  # 10
        (-8.508, 0.889, 1.48749),
        (1585.162, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5644434A/embodiment-6")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
