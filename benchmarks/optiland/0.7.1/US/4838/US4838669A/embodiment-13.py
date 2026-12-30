"""Zoom lens, 7 elements, 36 to 67.9 mm, f/4.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (11.641, 7.009868),
    2: (6.066, 20.98209),
    3: (2.288, 38.84052),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 4.9318e-05, -3.2483e-09, 6.5242e-10),
    11: (0.0, -3.867e-05, 1.3024e-08, -2.2976e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (19.913, 2.42, 1.6727),  # 1
        (33.304, 2.2, None),
        (-17.608, 1.2, 1.80518),
        (-1401.806, 1.55, None),
        (86.311, 3.27, 1.57309),  # 5
        (-45.328, 0.15, None),
        (41.068, 3.29, 1.57135),
        (-18.837, 0.5, None),
        (INF, d9, None),
        (INF, 3.86, 1.57135),  # 10
        (-27.788, 0.15, None),
        (-71.058, 1.2, 1.741),
        (57.039, 5.8, None),
        (-10.218, 1.75, 1.734),
        (-21.143, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838669A/embodiment-13")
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
