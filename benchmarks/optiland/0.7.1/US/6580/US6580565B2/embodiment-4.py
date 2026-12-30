"""Zoom lens, 9 elements, 7.9 to 28.84 mm, f/2.5 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d2, d8, d16, d20
    1: (2.59, 20.03, 3.38, 0.009796),
    2: (8.06, 7.37, 10.0, 0.023748),
    3: (9.36, 1.76, 19.09, 0.02551),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -0.00071354, -1.0653e-05, -3.4551e-07),
}  # fmt: skip


def rows(d2, d8, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (46.519, 3.53, 1.48749),  # 1
        (-62.636, d2, None),
        (-42.571, 1.0, 1.83481),
        (12.31, 1.94, None),
        (-37.949, 1.0, 1.804),  # 5
        (25.808, 2.12, None),
        (25.213, 2.18, 1.80518),
        (-51.563, d8, None),
        (INF, 0.9, None),
        (14.393, 1.99, 1.6516),  # 10
        (-78.019, 0.64, None),
        (9.487, 3.43, 1.58913),
        (-32.644, 4.13, 1.80518),
        (9.2, 1.7, None),
        (11.263, 1.77, 1.58913),  # 15
        (9.781, d16, None),
        (82.36, 2.14, 1.64769),
        (-17.715, 3.5, None),
        (INF, 2.0, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6580565B2/embodiment-4")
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
