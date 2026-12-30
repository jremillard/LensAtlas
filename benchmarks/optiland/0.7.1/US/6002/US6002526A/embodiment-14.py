"""Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d16, d18, d20
    1: (2.742, 9.1, 24.47, 3.2, 7.080221),
    2: (16.742, 6.998, 10.857, 3.7, 39.29202),
    3: (33.742, 0.481, 2.5, 4.1, 77.755858),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -5.4576e-07, 3.6121e-09, -5.418e-11, 2.8687e-13, -6.1819e-16),
    5: (0.0, 1.5595e-05, 1.0752e-07, -6.2298e-10, 1.3699e-12, -2.7882e-15),
    8: (0.0, 2.6334e-05, 1.6845e-07, 1.4229e-09, -1.6403e-11, 4.0194e-14),
    15: (0.0, 8.9173e-06, 4.9406e-07, -1.7305e-08, 2.2222e-10, -9.1183e-14),
    17: (0.0, 1.6014e-06, -1.4312e-07, 4.6824e-09, -2.5385e-11, -2.8051e-14),
    18: (0.0, -1.6857e-05, -1.2711e-07, 2.1265e-09, 4.1439e-12, -1.2654e-13),
}  # fmt: skip


def rows(d4, d8, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (33.61, 2.0, 1.84666),  # 1
        (25.1, 0.4, None),
        (27.548, 5.0, 1.5168),
        (753.614, d4, None),
        (-52.743, 1.4, 1.807),  # 5
        (13.245, 0.5, None),
        (13.812, 4.8, 1.78472),
        (122.571, d8, None),
        (INF, 11.0, 1.5168),
        (INF, 0.4, None),  # 10
        (INF, 0.5, None),
        (22.313, 1.0, 1.84666),
        (14.288, 0.3, None),
        (14.606, 4.7, 1.51728),
        (-22.509, 0.2, None),  # 15
        (INF, d16, None),
        (-54.612, 3.8, 1.84666),
        (-25.402, d18, None),
        (-14.306, 1.302, 1.744),
        (343.832, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6002526A/embodiment-14")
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
