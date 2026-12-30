"""Zoom lens, 7 elements, 32.501 to 61.215 mm, f/3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (1.5146, 9.868, 8.233893),
    2: (3.4586, 7.7135, 12.252107),
    3: (5.8346, 4.222, 22.129844),
    4: (7.0978, 2.2718, 30.513431),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.292, 4.4948e-05, 8.10133e-08, -1.19523e-09, 4.15271e-12),
    11: (-0.0722, 3.48076e-05, 8.51815e-08, -6.72791e-10, 3.91672e-12),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-25.7525, 1.136, 1.834),  # 1
        (-45.0155, 0.126, None),
        (21.8849, 5.049, 1.48749),
        (-44.1037, d4, None),
        (INF, 2.524, None),  # 5
        (-15.5003, 2.651, 1.62041),
        (-33.75, 2.84, None),
        (40.4452, 1.01, 1.7552),
        (16.4018, 4.733, 1.6935),
        (-20.9607, d10, None),  # 10
        (-33.431, 2.524, 1.80518),
        (-29.6758, 2.777, None),
        (-14.6741, 1.136, 1.6516),
        (140.6212, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6108137A/example-7")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
