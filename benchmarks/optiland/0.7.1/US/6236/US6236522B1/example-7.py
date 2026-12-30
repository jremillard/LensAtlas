"""Zoom lens, 5 elements, 39.141 to 87.291 mm, f/4.64 to 7.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d10
    1: (2.872, 16.174, 9.213166),
    2: (11.2, 7.924, 24.160258),
    3: (17.803, 1.2, 45.286219),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.2798, 7.0451e-05, 1.0425e-06, -1.214e-08, 1.8605e-10),
    9: (0.4987, 4.2947e-05, 6.5596e-07, -5.2255e-09, 2.2014e-11),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (19.7631, 3.2, 1.72916),  # 1
        (66.7106, 1.7, 1.84666),
        (31.7869, d3, None),
        (INF, 4.6152, None),
        (-7.4599, 1.2486, 1.58144),  # 5
        (-8.7908, 0.1249, None),
        (-91.5532, 4.752, 1.43875),
        (-11.9919, d8, None),
        (-16.6576, 1.8, 1.456),
        (173.8937, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236522B1/example-7")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
