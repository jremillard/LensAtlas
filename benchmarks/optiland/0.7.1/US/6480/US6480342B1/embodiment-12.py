"""Zoom lens, 6 elements, 39.32 to 111.114 mm, f/4.76 to 11.23. Optiland 0.7.1.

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

POSITIONS = {  # d7, d13
    1: (13.18, 9.9),
    2: (6.8, 30.43),
    3: (2.03, 73.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (69.088, 3.91897e-05, 7.91371e-07, -5.3086e-08, 1.81211e-09, -2.68485e-11),
    8: (-98.217, 2.97785e-05, 2.24204e-07, 1.98202e-08, -3.37356e-10, 2.03373e-12),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (59.331, 1.5, 1.8061),  # 1
        (57.811, 3.68, None),
        (148.429, 1.4, 1.69895),
        (21.544, 2.2, None),
        (31.905, 4.14, 1.53996),  # 5
        (-12.58, 1.0, None),
        (INF, d7, None),
        (-68.507, 2.0, 1.52542),
        (-143.54, 0.55, None),
        (208.373, 2.94, 1.58144),  # 10
        (-57.945, 4.12, None),
        (-10.79, 1.4, 1.6968),
        (-53.119, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480342B1/embodiment-12")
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
