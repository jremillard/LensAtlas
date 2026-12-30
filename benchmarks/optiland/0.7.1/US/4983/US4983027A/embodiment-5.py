"""Zoom lens, 11 elements, 36.2 to 97.8 mm, f/5 to 8.2. Optiland 0.7.1.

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
    1: (1.957, 11.689, 8.226465),
    2: (6.197, 6.812, 25.59439),
    3: (17.256, 2.473, 37.95071),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -0.0003748, -2.7472e-06, -1.2555e-07, 5.578e-11, 4.1099e-12),
    16: (0.0, 6.9067e-05, -3.6197e-07, 3.6949e-09, -2.9251e-11, -8.9148e-14),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (49.731, 1.468, 1.84666),  # 1
        (29.634, 2.739, 1.5168),
        (106.602, 0.147, None),
        (18.234, 3.131, 1.5168),
        (48.477, d5, None),  # 5
        (-32.251, 0.978, 1.7725),
        (11.332, 0.106, None),
        (10.786, 1.5, 1.80518),
        (72.603, 3.424, None),
        (58.89, 1.468, 1.4914),  # 10
        (-28.157, 0.202, None),
        (-17.479, 0.978, 1.84666),
        (31.057, 0.109, None),
        (22.854, 3.0, 1.72),
        (-10.222, d15, None),  # 15
        (-21.413, 1.957, 1.5834),
        (-26.383, 1.957, None),
        (-14.298, 1.174, 1.7725),
        (35.842, 3.4, 1.80518),
        (-196.693, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4983027A/embodiment-5")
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
