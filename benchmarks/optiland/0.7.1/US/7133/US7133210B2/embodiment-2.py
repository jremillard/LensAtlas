"""Viewfinder eyepiece with adjustable dioptres, 53.63 to 56.79 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d3, d5
    1: (18.5, 3.8, 1.7),
    2: (19.1, 3.0, 2.5),
    3: (21.5, 1.35, 4.15),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.1919, -1.2434e-06, -2.5478e-08, -9.6492e-11),
    5: (-0.4524, 4.017e-06, 1.7457e-08, -2.8072e-11),
}  # fmt: skip


def rows(d1, d3, d5):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (-15.25078, 5.0, 1.49108),
        (-26.73317, d3, None),
        (47.40778, 6.3, 1.67396),
        (-22.68702, d5, None),  # 5
        (-86.74734, 1.5, 1.84666),
        (86.74734, 2.0, None),
        (INF, 71.114, 1.5168),
        (INF, 4.3, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7133210B2/embodiment-2")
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
