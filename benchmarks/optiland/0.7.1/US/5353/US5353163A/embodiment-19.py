"""Zoom lens, 7 elements, 24.699 to 47.002 mm, f/3.96 to 7.6. Optiland 0.7.1.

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
    1: (13.372, 5.600933),
    2: (7.5415, 18.819542),
    3: (3.9717, 34.219594),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 3.784e-05, 6.94e-07, -4.462e-09, 5.012e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (21.944, 1.4, 1.60311),  # 1
        (9.227, 7.41, None),
        (15.248, 5.0, 1.66755),
        (-63.535, 1.5, None),
        (-22.358, 3.67, 1.79631),  # 5
        (10.488, 3.5, 1.5186),
        (-18.87, 0.2, None),
        (53.861, 2.8, 1.5186),
        (-14.283, d9, None),
        (-22.342, 2.3, 1.71736),  # 10
        (-17.827, 4.95, None),
        (-10.139, 1.3, 1.7481),
        (-33.026, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353163A/embodiment-19")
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
