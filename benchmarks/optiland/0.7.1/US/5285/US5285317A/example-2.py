"""Zoom lens, 11 elements, 6.69 to 50.47 mm, f/1.4 to 2.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d17, d20, d24
    1: (1.0, 11.812, 2.466, 2.128, 0.09983067),
    2: (9.638, 6.168, 6.715, 3.523, 0.1081469),
    3: (14.35, 1.0, 14.406, 1.0, 0.1004654),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00018935, -2.3305e-07, -1.3264e-08),
    18: (0.0, -0.00013448, 1.8898e-06, -4.0886e-08),
}  # fmt: skip


def rows(d5, d10, d17, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (50.2819, 1.0, 1.84666),  # 1
        (24.5517, 5.1, 1.60311),
        (-68.8981, 0.15, None),
        (19.6834, 3.2, 1.60311),
        (55.3377, d5, None),  # 5
        (43.4657, 0.9, 1.6935),
        (7.4173, 2.0, None),
        (-8.7246, 0.8, 1.6935),
        (10.7211, 2.3, 1.84666),
        (74.0414, d10, None),  # 10
        (INF, 1.5, None),
        (10.1707, 4.1, 1.6935),
        (-51.2962, 0.2, None),
        (14.385, 3.0, 1.744),
        (-99.3361, 0.2, None),  # 15
        (128.4664, 0.9, 1.76182),
        (6.6124, d17, None),
        (10.3061, 4.8, 1.6935),
        (-13.1378, 1.0, 1.84666),
        (-38.1228, d20, None),  # 20
        (INF, 5.1, 1.54771),
        (INF, 1.21, None),
        (INF, 0.6, 1.48749),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5285317A/example-2")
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
