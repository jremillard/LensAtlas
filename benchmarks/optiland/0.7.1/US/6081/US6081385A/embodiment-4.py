"""Zoom lens, 14 elements, 22.75 to 155.17 mm, f/4.6 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14, d21, d27
    1: (1.3, 15.077, 5.061, 32.9999),
    2: (20.638, 7.879, 1.508, 49.30721),
    3: (34.123, 1.2, 0.7, 62.27533),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 3.6769989e-06, 4.1248601e-08, -1.4463614e-09, 1.3336293e-11, -4.2968679e-14),
    21: (0.0, 2.4207157e-05, -4.836184e-08, 5.9586676e-10, 1.1850291e-11, -8.304927e-14),
    22: (0.0, 3.8207372e-06, -1.4625447e-07, 6.1670087e-10, 3.2098242e-11, 2.0509427e-13),
    24: (0.0, -5.06031e-06, -1.9631458e-06, 6.8324345e-08, -1.6425773e-09, 1.3554701e-11),
    25: (0.0, 6.6529459e-05, -1.4010843e-06, 4.9766763e-08, -1.2822056e-09, 1.1654932e-11),
}  # fmt: skip


def rows(d6, d14, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (72.851, 0.85, 1.8335),  # 1
        (48.826, 0.01, 1.514),
        (48.826, 6.731, 1.60311),
        (-743.052, 0.1, None),
        (36.142, 3.894, 1.4931),  # 5
        (77.414, d6, None),
        (62.17, 0.85, 1.76743),
        (11.086, 4.431, None),
        (-29.539, 0.85, 1.7545),
        (45.461, 0.1, None),  # 10
        (24.289, 2.344, 1.8335),
        (-87.444, 3.182, None),
        (-19.038, 0.85, 1.7545),
        (-53.952, d14, None),
        (INF, 0.1, None),  # 15
        (22.055, 2.988, 1.51823),
        (-44.073, 0.1, None),
        (19.991, 5.297, 1.48749),
        (-64.818, 0.984, None),
        (-30.83, 0.85, 1.84666),  # 20
        (59.733, d21, None),
        (18.29, 3.059, 1.51742),
        (-22.116, 0.881, None),
        (-99.846, 0.85, 1.76743),
        (19.53, 4.796, None),  # 25
        (44.719, 1.465, 1.67339),
        (469.62, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081385A/embodiment-4")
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
