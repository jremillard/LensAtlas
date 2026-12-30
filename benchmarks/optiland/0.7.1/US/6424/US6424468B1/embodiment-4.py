"""Viewfinder eyepiece for a single-lens reflex camera, 61.3 to 62.8 mm, 3 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d12
    1: (2.5, 9.5, 17.5),
    2: (5.0, 7.0, 19.9),
    3: (7.5, 4.5, 22.2),
}

ASPHERES = {  # surface: K, A3
    8: (0.0, -6.158e-08),
}  # fmt: skip


def rows(d8, d10, d12):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, 1.2, 1.49108),  # 1
        (INF, 2.25, None),
        (INF, 86.518, 1.5168),
        (INF, 0.5, None),
        (22.856, 6.9, 1.713),  # 5
        (800.0, 6.5, None),
        (-102.597, 1.5, 1.583),
        (12.959, d8, None),
        (21.022, 3.5, 1.713),
        (120.0, d10, None),  # 10
        (INF, 1.0, 1.52216),
        (INF, d12, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6424468B1/embodiment-4")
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
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
