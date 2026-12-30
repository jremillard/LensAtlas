"""Zoom lens, 11 elements, 36.2 to 97.8 mm, f/5.1 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20
    1: (1.957, 16.143, 7.66333),
    2: (5.071, 8.964, 29.83549),
    3: (19.324, 2.473, 41.87628),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -0.00022872, 8.7387e-08, -1.1491e-07, 1.1307e-10, 4.5618e-12),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (102.525, 1.468, 1.84666),  # 1
        (37.707, 2.739, 1.51823),
        (-532.388, 0.147, None),
        (19.235, 3.131, 1.51823),
        (59.524, d5, None),  # 5
        (-27.735, 0.978, 1.7545),
        (10.726, 0.174, None),
        (11.414, 1.5, 1.84666),
        (46.568, 3.424, None),
        (35.498, 1.468, 1.4914),  # 10
        (-27.311, 0.17, None),
        (-17.618, 0.978, 1.84666),
        (48.023, 0.032, None),
        (30.722, 3.0, 1.72),
        (-11.079, d15, None),  # 15
        (-37.45, 1.957, 1.5834),
        (-78.296, 1.957, None),
        (-21.511, 1.174, 1.7725),
        (28.553, 3.4, 1.80741),
        (-292.907, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4983027A/embodiment-9")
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
