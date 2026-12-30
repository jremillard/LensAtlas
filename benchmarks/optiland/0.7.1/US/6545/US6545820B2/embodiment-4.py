"""Zoom lens, 7 elements, 29.74 to 120 mm, f/3.9 to 15.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (9.87, 9.900144),
    2: (3.78, 46.174791),
    3: (1.81, 93.678182),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -1.209e-05, 2.09e-07, 0.0),
    8: (0.0, 8.49e-05, 1.831e-08, 0.0),
    9: (0.0, 5.765e-05, 9.375e-07, 1.138e-08),
    10: (0.0, -3.126e-05, 1.3e-06, 1.879e-08),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-15.311, 1.25, 1.83481),  # 1
        (12.286, 4.01, 1.66446),
        (-37.835, 0.12, None),
        (15.811, 4.86, 1.48749),
        (-11.02, 1.13, 1.80518),  # 5
        (-41.27, 0.13, None),
        (50.708, 3.01, 1.7185),
        (-16.073, d8, None),
        (-80.297, 3.13, 1.6668),
        (-34.442, 4.9, None),  # 10
        (-9.279, 1.76, 1.72916),
        (-129.476, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6545820B2/embodiment-4")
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
