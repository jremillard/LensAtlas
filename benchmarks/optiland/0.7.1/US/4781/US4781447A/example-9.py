"""Zoom lens, 7 elements, 39.1 to 73.7 mm, f/3.6 to 6.8. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11, d13
    1: (11.668, 1.779, 7.368522),
    2: (5.929, 19.086, 7.3555),
    3: (1.748, 42.839, 7.322288),
}

ASPHERES = {  # surface: K, A4, A6
    12: (-704.8483, 1.71158e-06, -1.33957e-09),
}  # fmt: skip


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (14.071, 2.03, 1.8061),  # 1
        (49.5, 0.6, None),
        (-47.749, 0.8, 1.6),
        (13.21, 5.62, None),
        (40.11, 0.75, 1.84666),  # 5
        (17.537, 2.78, 1.7725),
        (-26.007, d7, None),
        (-51.664, 3.35, 1.62004),
        (-17.76, 2.5, None),
        (-14.873, 1.33, 1.7725),  # 10
        (137.758, d11, None),
        (252.847, 8.08, 1.491),
        (-44.727, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4781447A/example-9")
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
print(json.dumps(out))
