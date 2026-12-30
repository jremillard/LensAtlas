"""Zoom lens, 10 elements, 9.99 to 29.92 mm, f/2.81 to 2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d20
    1: (4.302, 14.877, 4.93, 5.763, 5.0),
    2: (11.822, 7.357, 3.636, 7.054, 5.0),
    3: (15.584, 3.595, 4.06, 6.637, 5.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-4.039091, 4.8185e-05, -2.42236e-06, 1.17089e-07, -2.11988e-09),
}  # fmt: skip


def rows(d5, d10, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (57.11, 1.0, 1.847),  # 1
        (26.316, 5.66, 1.62),
        (727.639, 0.1, None),
        (24.338, 4.04, 1.744),
        (90.011, d5, None),  # 5
        (418.807, 0.8, 1.806),
        (7.258, 3.03, None),
        (-24.535, 1.03, 1.518),
        (8.556, 2.03, 1.847),
        (54.543, d10, None),  # 10
        (INF, 1.0, None),
        (17.457, 2.06, 1.774),
        (-23.012, 1.013, None),
        (-13.992, 0.8, 1.728),
        (-56.548, d15, None),  # 15
        (17.785, 1.85, 1.847),
        (8.487, 2.97, 1.589),
        (-17.827, d18, None),
        (INF, 5.0, 1.517),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969879A/embodiment-3")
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
