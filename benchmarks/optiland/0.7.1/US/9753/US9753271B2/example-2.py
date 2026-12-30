"""Eyepiece of a single-lens reflex finder, behind a pentaprism, 4 elements, 73.4 to 76.6 mm. Optiland 0.7.1.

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
    1: (22.0, 2.8, 2.7),
    2: (22.0, 5.0, 0.5),
    3: (22.0, 0.4, 5.1),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.5016, 4.6337e-06, 5.1922e-09, -1.1396e-11),
}  # fmt: skip


def rows(d1, d3, d5):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (-18.069, 4.93, 1.90366),
        (-25.552, d3, None),
        (104.236, 5.4, 1.7555),
        (-27.121, d5, None),  # 5
        (-56.134, 2.82, 2.00069),
        (-1159.197, 0.25, None),
        (INF, 110.53, 1.5168),
        (INF, 1.3, None),
        (65.035, 4.7, 1.56883),  # 10
        (INF, 2.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9753271B2/example-2")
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
