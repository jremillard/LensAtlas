"""Zoom lens, 13 elements, 36.033 to 103.011 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (1.3272, 15.0199, 8.8935, 41.74261),
    2: (12.173, 8.9324, 7.5246, 51.58697),
    3: (22.8825, 2.9214, 7.1646, 60.07225),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -3.724e-06, -6.826e-08, 4.312e-10, -1.677e-12),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (113.125, 1.5, 1.86074),  # 1
        (57.134, 7.3, 1.5186),
        (-126.031, 0.1, None),
        (33.04, 3.8, 1.6516),
        (54.293, d5, None),  # 5
        (52.18, 1.5, 1.67025),
        (12.713, 5.1, None),
        (-24.918, 1.1, 1.7481),
        (32.898, 2.3, 1.86074),
        (167.263, 0.1, None),  # 10
        (27.406, 1.9, 1.80458),
        (52.45, d12, None),
        (51.155, 3.5, 1.5186),
        (-38.045, 0.1, None),
        (20.881, 6.2, 1.50137),  # 15
        (-21.302, 3.0, 1.80384),
        (64.699, d17, None),
        (-7924.511, 4.5, 1.65844),
        (-23.176, 0.1, None),
        (78.513, 3.3, 1.6228),  # 20
        (-51.82, 2.4, None),
        (-19.489, 1.2, 1.79631),
        (-325.859, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5000551A/embodiment-8")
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
