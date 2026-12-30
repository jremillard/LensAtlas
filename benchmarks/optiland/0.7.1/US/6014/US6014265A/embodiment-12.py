"""Zoom lens, 6 elements, 23.3 to 97 mm, f/4.6 to 11.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (0.54306, 2.14139, 9.12343, 4.50047),
    2: (7.07095, 6.1396, 4.10938, 20.40028),
    3: (12.94157, 9.46476, 1.09997, 50.07177),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 5.4751e-06, 3.0824e-07, -4.825e-09, -1.8072e-13),
    11: (-0.0649, 0.00019397, 1.0963e-06, -5.2102e-08, 7.7101e-10),
    12: (-1.1814, 5.8573e-05, 2.7718e-07, -1.7293e-08, 3.3709e-11),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-26.8442, 1.5, 1.84666),  # 1
        (-70.5797, 0.1449, None),
        (37.4414, 3.1808, 1.48749),
        (-64.0264, d4, None),
        (12.7493, 2.0195, 1.72825),  # 5
        (18.8406, 3.0428, None),
        (INF, d7, None),
        (-9.1301, 1.5428, 1.80518),
        (-12.3479, 0.2, None),
        (19.8198, 5.2664, 1.48749),  # 10
        (-12.2303, d11, None),
        (-9.6622, 1.5, 1.72916),
        (1270.6906, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014265A/embodiment-12")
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
