"""Viewfinder eyepiece, 4 elements, 43.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d10
    1: (4.22823, 0.97177, 1000.0),
    2: (2.61562, 2.58438, -1000.0),
    3: (0.991, 4.209, -333.333),
}

ASPHERES = {  # surface: K, A4, A6
    5: (1.98, -4.9135e-06, -5.9e-09),
    6: (-0.147, -1.1114e-05, -8.39e-09),
}  # fmt: skip


def rows(d4, d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 85.0, 1.58313),  # 1
        (INF, 0.8, None),
        (125.21, 1.8, 1.58423),
        (42.6776, d4, None),
        (24.8349, 7.3, 1.52542),  # 5
        (-65.978, d6, None),
        (19.65, 6.7, 1.7725),
        (34.06, 6.8, 1.78472),
        (11.423, 19.0, None),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7605983B2/example-1")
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
out["diopter_1"] = None  # this program cannot calculate it
out["diopter_2"] = None  # this program cannot calculate it
out["diopter_3"] = None  # this program cannot calculate it
print(json.dumps(out))
