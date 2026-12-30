"""Zoom lens, 6 elements, 39.1 to 145.5 mm, f/4.36 to 11. Optiland 0.7.1.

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
    1: (0.2, 3.297, 18.629, 7.0),
    2: (9.132, 13.431, 8.495, 27.419),
    3: (17.978, 20.926, 1.0, 64.287),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 3.49942e-05, 4.4998e-07, 3.33849e-10, -1.91736e-10),
    12: (-0.64236, 2.55484e-05, 7.33897e-07, -1.36011e-08, 5.71927e-11),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-28.39, 2.494, 1.84666),  # 1
        (-92.579, 0.125, None),
        (85.188, 3.571, 1.48749),
        (-33.911, d4, None),
        (26.716, 2.66, 1.84666),  # 5
        (52.926, 5.303, None),
        (INF, d7, None),
        (-16.233, 1.5, 1.84666),
        (-28.266, 1.211, None),
        (61.727, 5.0, 1.52542),  # 10
        (-16.849, d11, None),
        (-14.163, 2.0, 1.52542),
        (81.186, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014265A/embodiment-8")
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
