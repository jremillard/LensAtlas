"""Zoom lens, 10 elements, 6.9 to 38.8 mm, f/1.45 to 2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19, d21
    1: (0.9, 11.636, 4.465, 3.521, 0.1295805),
    2: (6.827, 5.708, 2.7, 5.287, 0.1294937),
    3: (11.236, 1.3, 5.987, 2.0, 0.1278612),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00015714, -1.8163e-06, 7.0381e-09),
    18: (0.0, -0.00022486, -5.0608e-06, 2.7776e-08),
}  # fmt: skip


def rows(d5, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (46.6262, 1.1, 1.84666),  # 1
        (21.8337, 4.6, 1.60311),
        (-53.5341, 0.15, None),
        (14.4337, 2.9, 1.60311),
        (33.804, d5, None),  # 5
        (-152.2103, 0.9, 1.6968),
        (6.5436, 2.3, None),
        (-9.8267, 0.8, 1.60311),
        (8.4818, 1.9, 1.84666),
        (45.4524, d10, None),  # 10
        (INF, 1.7, None),
        (10.0679, 3.6, 1.58913),
        (-62.2959, 0.15, None),
        (8.9432, 4.0, 1.72),
        (-71.7917, 0.15, None),  # 15
        (-202.7666, 0.8, 1.80518),
        (5.4043, d17, None),
        (7.7606, 3.3, 1.58913),
        (-41.3529, d19, None),
        (INF, 6.0, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189558A/embodiment-6")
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
