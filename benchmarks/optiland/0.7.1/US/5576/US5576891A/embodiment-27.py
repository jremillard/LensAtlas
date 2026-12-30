"""Zoom lens, 7 elements, 39.13 to 101.915 mm, f/4.6 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (16.11, 6.994715),
    2: (7.71, 31.01407),
    3: (2.5, 69.81518),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-8.12342, -1.53469e-05, -5.12555e-08, -3.74477e-10, -3.24038e-12),
    10: (0.40866, -7.12913e-06, -1.57131e-07, 1.3647e-09, -9.3187e-12),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (13.481, 2.05, 1.60342),  # 1
        (20.084, 1.97, None),
        (-16.014, 1.5, 1.883),
        (21.455, 3.86, 1.58913),
        (-18.712, 0.1, None),  # 5
        (46.331, 3.73, 1.58913),
        (-18.139, 0.5, None),
        (INF, d8, None),
        (-93.424, 3.41, 1.702),
        (-19.861, 2.3, None),  # 10
        (-14.289, 1.5, 1.7725),
        (-392.408, 3.18, None),
        (-19.337, 1.8, 1.48749),
        (-40.376, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-27")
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
