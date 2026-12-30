"""Viewfinder eyepiece with adjustable dioptres, 53.89 to 57.53 mm. Optiland 0.7.1.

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
    2: (19.5, 3.0, 2.5),
    3: (21.5, 1.4, 4.1),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-0.0166, 5.0195e-07, -1.042e-07, 1.9322e-10),
    5: (-0.1891, 3.9791e-06, 6.848e-08, -1.8551e-10),
}  # fmt: skip


def rows(d1, d3, d5):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (-14.4342, 5.0, 1.49108),
        (-22.42965, d3, None),
        (35.88808, 6.5, 1.50871),
        (-18.3598, d5, None),  # 5
        (-58.4221, 1.5, 1.84666),
        (174.05687, 2.0, None),
        (INF, 71.114, 1.5168),
        (INF, 4.4, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7133210B2/embodiment-1")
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
