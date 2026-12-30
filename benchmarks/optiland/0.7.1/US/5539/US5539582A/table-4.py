"""Zoom lens, 7 elements, 36 to 101.8 mm, f/4.1 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d5, d12, d16
    1: (12.174, 6.0, 12.994, 12.595228),
    2: (6.241, 6.0, 5.886, 36.162287),
    3: (2.3, 0.6, 3.1, 65.804374),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.349e-05, 5.7968e-07, -2.8297e-08, 5.8215e-10, -4.3174e-12),
    7: (0.0, 4.3054e-05, 4.2251e-07, -2.4463e-08, 6.4551e-10, -5.7864e-12),
    13: (0.0, 4.6482e-05, -1.6344e-07, 9.1403e-09, -8.9265e-11, 4.5987e-13),
}  # fmt: skip


def rows(d4, d5, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (120.758, 1.1, 1.72),  # 1
        (16.837, 1.85, None),
        (18.292, 4.0, 1.68893),
        (41.695, d4, None),
        (INF, d5, None),  # 5
        (14.104, 4.5, 1.60311),
        (-1064.248, 0.5, None),
        (-83.533, 4.0, 1.84666),
        (18.197, 1.3, None),
        (32.23, 3.65, 1.65446),  # 10
        (-20.465, 1.65, None),
        (INF, d12, None),
        (-61.538, 3.75, 1.5834),
        (-17.443, 2.45, None),
        (-11.413, 1.0, 1.744),  # 15
        (-119.322, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539582A/table-4")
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
