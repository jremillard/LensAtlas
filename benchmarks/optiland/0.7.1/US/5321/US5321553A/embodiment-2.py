"""Zoom lens with an aspheric front lens, 36 to 68 mm, embodiment 2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d19
    1: (48.091, 43.186216),
    2: (25.417, 54.884775),
    3: (12.798, 67.181911),
}

ASPHERES = {  # surface: K, A6, A8, A10
    4: (-0.55, 8.078e-10, 0.0, 6e-16),
}  # fmt: skip


def rows(d4, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (230.342, 7.0, 1.69895),  # 1
        (-202.742, 1.5, None),
        (-194.411, 1.493, 1.7481),
        (37.731, d4, None),
        (59.25, 1.2, 1.7409),  # 5
        (32.104, 3.6, None),
        (31.99, 7.0, 1.62041),
        (-66.819, 0.5, None),
        (22.986, 5.0, 1.62041),
        (-54.14, 1.2, 1.744),  # 10
        (47.588, 10.048, None),
        (-50.947, 1.5, 1.7495),
        (26.694, 4.0, None),
        (-151.83, 2.0, 1.79504),
        (-35.0, 1.0, 1.80411),  # 15
        (-41.303, 0.2, None),
        (99.411, 4.5, 1.77279),
        (-14.213, 1.7, 1.72342),
        (-133.381, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5321553A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
