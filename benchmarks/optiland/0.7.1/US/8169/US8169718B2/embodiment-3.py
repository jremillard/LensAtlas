"""Zoom lens, 16 elements, 10.29 to 23.39 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.51  # no value depends on it

POSITIONS = {  # d7, d14, d17, d26
    1: (22.252, 1.0, 10.6954, 38.918311),
    2: (11.5339, 7.8478, 5.7013, 45.798881),
    3: (4.8871, 14.5915, 0.8, 57.954211),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-23.358778, 1.38306e-05, -2.84728e-08, 4.73046e-11, -4.18342e-14, 1.5734e-17),
    2: (-0.865462, 6.17175e-07, 6.24054e-08, -1.843e-10, 3.28276e-13, 7.73908e-16),
    5: (1.536049, 2.93177e-05, -1.26814e-07, 8.44851e-10, -3.24948e-12, 6.3429e-15),
    24: (-0.133768, -1.02523e-05, 1.05589e-08, 2.25709e-11, 1.59981e-13, 0.0),
}  # fmt: skip


def rows(d7, d14, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (91.2892, 3.0, 1.7433),  # 1
        (13.3, 17.1746, None),
        (-550.1946, 1.1, 1.83481),
        (26.8414, 0.25, 1.5146),
        (31.7796, 0.838, None),  # 5
        (19.6685, 4.8948, 1.69895),
        (43.3886, d7, None),
        (INF, 1.6759, None),
        (-70.7449, 2.4534, 1.68893),
        (-14.1775, 0.8, 1.883),  # 10
        (-37.9248, 0.15, None),
        (33.1085, 3.7574, 1.58913),
        (-14.2673, 0.7937, 1.8061),
        (-28.7457, d14, None),
        (-29.9856, 0.8, 1.8042),  # 15
        (23.8293, 2.5887, 1.92286),
        (241.4124, d17, None),
        (40.5319, 4.7504, 1.497),
        (-35.4136, 0.15, None),
        (49.8255, 0.9, 1.90366),  # 20
        (17.3, 11.4746, 1.497),
        (-14.5, 0.9, 1.90366),
        (-20.5448, 0.2, None),
        (-34.3632, 0.2, 1.5146),
        (-31.0708, 1.3, 1.834),  # 25
        (-37.8865, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8169718B2/embodiment-3")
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
