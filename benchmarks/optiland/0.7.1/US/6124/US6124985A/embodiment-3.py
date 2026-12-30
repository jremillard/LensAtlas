"""Magnifier, 7 elements, 25.71 to 60.61 mm, f/4.3 to 1.8. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d13
    1: (17.62, 2.92, 40.25),
    2: (8.15, 12.39, 37.19),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, 9.835e-05, 0.0),
    7: (0.0, -8.168e-06, 2.454e-09),
    8: (0.0, 4.822e-06, 8.747e-10),
}  # fmt: skip


def rows(d2, d6, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (26.752, 3.0, 1.60311),  # 1
        (-206.142, d2, None),
        (-16.5, 1.5, 1.804),
        (46.419, 1.18, None),
        (-45.0, 1.5, 1.49176),  # 5
        (43.832, d6, None),
        (85.928, 8.8, 1.49176),
        (-27.247, 0.2, None),
        (-508.76, 3.5, 1.80518),
        (45.0, 11.6, 1.6516),  # 10
        (-45.0, 0.2, None),
        (49.069, 11.5, 1.6516),
        (-135.62, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124985A/embodiment-3")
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
