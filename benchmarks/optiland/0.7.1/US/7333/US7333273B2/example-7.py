"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d16, d22
    1: (33.501, 1.104, 8.88, 38.499),
    2: (9.235, 4.583, 5.407, 53.135),
    3: (1.1, 7.955, 2.02, 68.502),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.7937e-05, 1.9985e-08, 7.7638e-12, 1.32429e-13),
    18: (0.0, 1.32435e-05, 1.03858e-07, -1.69082e-09, 8.76925e-12),
}  # fmt: skip


def rows(d7, d12, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (45.3636, 1.0, 1.58913),  # 1
        (18.0047, 0.1, 1.55389),
        (16.2706, 9.6651, None),
        (-111.9321, 1.0, 1.58913),
        (30.9798, 4.0188, None),  # 5
        (37.2483, 3.198, 1.84666),
        (82.4283, d7, None),
        (29.2959, 2.8333, 1.581439),
        (-45.4968, 1.2436, None),
        (26.9363, 3.5, 1.51633),  # 10
        (-30.2204, 1.0, 1.84666),
        (170.5988, d12, None),
        (INF, 1.8561, None),
        (-35.3429, 2.0, 1.784718),
        (-13.6521, 1.0, 1.72342),  # 15
        (54.7652, d16, None),
        (-63.7885, 0.5, 1.58518),
        (74.9879, 0.1, None),
        (80.0562, 3.2643, 1.51633),
        (-23.3244, 0.1, None),  # 20
        (225.0632, 2.3577, 1.51633),
        (-43.0774, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7333273B2/example-7")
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
