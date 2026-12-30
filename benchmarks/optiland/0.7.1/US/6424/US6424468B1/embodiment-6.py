"""Viewfinder eyepiece for a single-lens reflex camera, 60.3 to 63.2 mm, 4 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d13
    1: (4.9, 1.7, 18.2),
    2: (3.3, 3.3, 20.0),
    3: (1.2, 5.4, 20.1),
}

ASPHERES = {  # surface: K, A2, A4
    5: (0.0, -8e-05, -1e-10),
}  # fmt: skip


def rows(d6, d8, d13):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 1.2, 1.49108),  # 1
        (INF, 2.25, None),
        (INF, 86.518, 1.5168),
        (INF, 0.5, None),
        (17.632, 6.0, 1.49108),  # 5
        (60.0, d6, None),
        (68.0, 1.0, 1.80518),
        (16.285, d8, None),
        (21.6, 6.1, 1.79631),
        (-32.099, 7.5, 1.72),  # 10
        (67.327, 3.5, None),
        (INF, 1.0, 1.52216),
        (INF, d13, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6424468B1/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
