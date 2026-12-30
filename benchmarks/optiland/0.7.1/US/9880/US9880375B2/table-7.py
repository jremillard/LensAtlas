"""Zoom lens, 10 elements, 3.1 to 8 mm, f/1.26 to 1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d6, d18
    1: (16.87, 4.91, 0.5),
    2: (6.24, 2.74, 2.81),
    3: (0.5, 0.5, 6.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 4.80522e-05, 1.14454e-07, 1.26956e-08, 0.0),
    7: (0.0, -0.000159433, -1.04267e-06, 1.62384e-08, -3.67473e-10),
    8: (0.0, 0.000221594, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d6, d18):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (322.085, 0.85, 1.816),  # 1
        (8.066, 5.61, None),
        (-12.777, 0.8, 1.43875),
        (9.692, 7.0, 1.72047),
        (293.33, d5, None),  # 5
        (INF, d6, None),
        (8.497, 3.0, 1.497),
        (-25.115, 0.3, None),
        (-45.72, 3.0, 1.497),
        (-8.636, 0.8, 1.757),  # 10
        (-13.13, 0.15, None),
        (21.441, 0.8, 1.757),
        (6.865, 0.52, None),
        (7.805, 3.5, 1.59522),
        (-11.124, 0.3, None),  # 15
        (-9.727, 0.8, 1.6134),
        (6.344, 4.5, 1.59522),
        (-20.284, d18, None),
        (INF, 2.78, 1.51633),
        (INF, 2.5, None),  # 20
        (INF, 0.5, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9880375B2/table-7")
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
