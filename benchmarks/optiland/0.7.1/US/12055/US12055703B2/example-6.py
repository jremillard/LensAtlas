"""Eyepiece for an electronic viewfinder, 3 elements, 16.09 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.8  # no value depends on it

POSITIONS = {  # d3, d9
    1: (3.541, 1.291),
    2: (3.832, 1.0),
    3: (4.062, 0.77),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (2.07138, 0.000134595, 8.71566e-07, 0.0),
    6: (-1.24408, -0.000160114, 0.0, 0.0),
    9: (-2.37653, -0.00015624, 1.01492e-06, -2.12223e-09),
}  # fmt: skip


def rows(d3, d9):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 1.2, 1.5168),  # 1
        (INF, 4.0, None),
        (INF, d3, None),
        (31.1922, 1.5001, 1.85135),
        (-16.0024, 3.3887, None),  # 5
        (-8.4382, 2.7, 1.6355),
        (166.0096, 0.554, None),
        (29.0269, 6.5, 1.5348),
        (-10.0612, d9, None),
        (INF, 0.8, 1.49171),  # 10
        (INF, 19.0, None),
        (INF, 0.0, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12055703B2/example-6")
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
