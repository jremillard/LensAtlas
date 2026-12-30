"""Zoom eyepiece, 8 elements, 65.52 to 25.7 mm, f/4.7 to 1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d15
    1: (19.29, 3.35, 41.350346),
    2: (10.96, 11.68, 38.681221),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, 9.89e-05, 1.667e-06),
    8: (0.0, 1.564e-05, 0.0),
}  # fmt: skip


def rows(d2, d6, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (30.897, 3.0, 1.7725),  # 1
        (-329.08, d2, None),
        (-16.5, 1.5, 1.744),
        (21.086, 2.33, None),
        (-16.841, 1.5, 1.49176),  # 5
        (-1631.0, d6, None),
        (-127.481, 3.5, 1.49176),
        (-37.552, 0.2, None),
        (-3228.0, 7.5, 1.60311),
        (-40.0, 0.2, None),  # 10
        (619.8, 3.5, 1.80518),
        (45.0, 15.0, 1.6516),
        (-45.0, 0.2, None),
        (55.488, 11.0, 1.6516),
        (-157.325, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124985A/embodiment-6")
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
print(json.dumps(out))
