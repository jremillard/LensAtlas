"""Zoom lens, 7 elements, 24.7 to 47 mm, f/4.08 to 7.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (13.2718, 5.973261),
    2: (7.3725, 19.221073),
    3: (3.7606, 34.657623),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 3.207e-05, 1.167e-07, 1.127e-09, 1.492e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (22.065, 1.4, 1.6968),  # 1
        (8.464, 3.3, None),
        (11.325, 5.74, 1.57501),
        (-30.545, 0.7, None),
        (-14.108, 3.61, 1.79631),  # 5
        (11.555, 3.5, 1.5186),
        (-14.313, 0.2, None),
        (46.612, 2.8, 1.5186),
        (-13.494, d9, None),
        (-26.529, 2.6, 1.744),  # 10
        (-19.655, 5.07, None),
        (-10.609, 1.3, 1.64),
        (-78.447, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353163A/embodiment-17")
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
