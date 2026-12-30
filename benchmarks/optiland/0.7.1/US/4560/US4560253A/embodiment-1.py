"""Zoom lens, 6 elements, 68.2 to 36 mm, f/4.1. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12
    1: (0.8, 59.261113),
    2: (16.86, 49.425565),
    3: (40.27, 41.858095),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.5960602e-07, 4.1911782e-10, 8.261163e-13),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (121.647, 2.0, 1.744),  # 1
        (24.152, 7.0, None),
        (28.562, 4.3, 1.7552),
        (44.012, d4, None),
        (34.035, 3.0, 1.67),  # 5
        (-291.28, 0.15, None),
        (22.42, 2.8, 1.67),
        (82.592, 3.899, None),
        (-118.156, 3.68, 1.75),
        (18.081, 3.6, None),  # 10
        (2547.965, 2.8, 1.70055),
        (-33.806, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4560253A/embodiment-1")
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
