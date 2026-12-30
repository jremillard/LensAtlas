"""Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.62 to 1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (0.929, 1.107, 0.086, 0.021, 0.01146864),
    2: (0.398, 0.825, 0.428, 0.487, 0.01088701),
    3: (0.269, 0.663, 0.559, 0.645, 0.01080479),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (-31.3719, -0.1093, 0.56935, -0.51073, 0.0, 0.15006, 0.0, -0.016721),
    2: (3.9995, 0.25235, 0.08786, -0.26471, 0.0, 0.11654, 0.0, 0.026313),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-2.323, 0.209, 1.491),  # 1
        (-2.337, 0.206, None),
        (-2.44, 0.065, 1.713),
        (1.57, d4, None),
        (-36.751, 0.136, 1.7995),  # 5
        (-3.162, 0.009, None),
        (1.697, 0.185, 1.8061),
        (9.81, d8, None),
        (1.449, 0.17, 1.6385),
        (-20.927, d10, None),  # 10
        (-3.12, 0.044, 1.8052),
        (1.203, 0.082, None),
        (-3.521, 0.093, 1.7995),
        (-1.5, 0.074, None),
        (-0.694, 0.065, 1.8052),  # 15
        (2.532, 0.297, 1.6204),
        (-1.035, 0.052, None),
        (13.482, 0.252, 1.7552),
        (-1.541, d19, None),
        (2.887, 0.214, 1.6516),  # 20
        (-4.73, 0.642, None),
        (INF, 1.03, 1.5163),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270092B2/example-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
