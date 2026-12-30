"""Compact zoom lens for 35 mm film, f = 29 to 38.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d10, d12
    1: (3.063, 0.276, 15.8, 6.0),
    2: (2.039, 7.69, 4.854, 16.946),
    3: (2.541, 3.119, 11.377, 10.423),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -8.197e-05, -1.149e-06, 6.871e-09, 2.958e-10),
}  # fmt: skip


def rows(d4, d9, d10, d12):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-19.489, 1.0, 1.8393),  # 1
        (-57.315, 1.1, None),
        (-16.491, 1.0, 1.48914),
        (-54.054, d4, None),
        (46.985, 2.7, 1.59911),  # 5
        (-19.197, 0.2, None),
        (15.36, 3.0, 1.51872),
        (-16.215, 2.5, 1.81265),
        (-53.873, d9, None),
        (INF, d10, None),  # 10
        (-10.944, 1.2, 1.49354),
        (-30.947, d12, None),
        (INF, 5.001, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5268792A/embodiment-9")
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
