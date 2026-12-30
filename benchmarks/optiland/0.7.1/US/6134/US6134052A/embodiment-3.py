"""Eyepiece, 4 elements, 12.39 to 6.23 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d5, d7
    1: (10.07, 6.319, -2.820331),
    2: (6.212, 13.228, -5.966449),
    3: (2.439, 18.681, -7.675318),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 0.0004575, -3.598e-06, 0.0),
    6: (0.0, 0.0003112, -3.055e-06, 1.467e-07),
}  # fmt: skip


def rows(d3, d5, d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (16.212, 1.5, 1.80518),  # 1
        (7.793, 4.7, 1.6516),
        (-44.419, d3, None),
        (16.568, 4.4, 1.49176),
        (-11.027, d5, None),  # 5
        (-90.559, 1.35, 1.49176),
        (9.679, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6134052A/embodiment-3")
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
