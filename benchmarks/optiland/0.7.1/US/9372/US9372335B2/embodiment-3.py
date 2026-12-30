"""Eyepiece of a single-lens reflex finder, behind a pentaprism, 3 elements, 56.58 to 52.39 mm. Optiland 0.7.1.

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

POSITIONS = {  # d3, d5
    1: (2.297, 2.935),
    2: (3.637, 1.595),
    3: (0.677, 4.555),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -4.516e-05, 1.036e-07, 0.0),
    5: (0.0, 9.168e-05, -5.229e-07, 1.298e-09),
    6: (0.0, 0.0, 1.461e-07, 0.0),
    7: (0.0, -3.144e-05, 3.534e-07, -3.7e-10),
}  # fmt: skip


def rows(d3, d5):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (INF, 18.7, None),  # 1
        (-11.571, 6.0, 1.52538),
        (-14.157, d3, None),
        (23.686, 5.6, 1.52538),
        (-38.154, d5, None),  # 5
        (-34.892, 2.55, 1.62133),
        (128.603, 1.922, None),
        (INF, 69.248, 1.51633),
        (INF, 2.55, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9372335B2/embodiment-3")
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
out["image_1"] = None  # this program cannot calculate it
out["image_2"] = None  # this program cannot calculate it
out["image_3"] = None  # this program cannot calculate it
print(json.dumps(out))
