"""Zoom lens, 7 elements, 24.7 to 47.001 mm, f/4.08 to 7.82. Optiland 0.7.1.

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
    1: (13.3694, 5.599901),
    2: (7.5413, 18.920627),
    3: (3.9729, 34.439005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 3.777e-05, 8.613e-07, -7.697e-09, 6.687e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (22.657, 1.4, 1.60311),  # 1
        (8.748, 6.5, None),
        (14.989, 6.4, 1.66755),
        (-41.143, 0.7, None),
        (-20.566, 3.2, 1.79631),  # 5
        (10.219, 3.5, 1.5186),
        (-18.896, 0.2, None),
        (75.085, 2.8, 1.5186),
        (-13.115, d9, None),
        (-25.378, 2.6, 1.71736),  # 10
        (-20.55, 5.4, None),
        (-10.144, 1.3, 1.74443),
        (-30.682, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353163A/embodiment-20")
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
