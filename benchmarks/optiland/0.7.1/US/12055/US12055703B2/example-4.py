"""Eyepiece for an electronic viewfinder, 2 elements, 21.78 mm. Optiland 0.7.1.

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

POSITIONS = {  # d3, d7
    1: (15.66, 3.055),
    2: (16.093, 2.623),
    3: (16.618, 2.097),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.000308279, 1.04626e-05, -1.94268e-07, 2.03695e-09),
    7: (0.0, -4.77431e-05, 3.86916e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 1.5, 1.5231),  # 1
        (INF, 1.35, None),
        (INF, d3, None),
        (-11.8756, 1.7, 1.6355),
        (-47.5094, 0.1, None),  # 5
        (16.7894, 1.5014, 1.5316),
        (-10.9428, d7, None),
        (INF, 0.8, 1.49171),
        (INF, 16.0, None),
        (INF, 0.0, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12055703B2/example-4")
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
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
