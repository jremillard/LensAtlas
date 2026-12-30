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

POSITIONS = {  # d4, d8, d16, d20
    1: (2.742, 8.3, 23.394, 7.49154),
    2: (18.742, 5.723, 10.744, 37.716051),
    3: (37.742, 0.489, 2.5, 73.177448),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -8.5013e-07, 3.2298e-09, -5.4523e-11, 2.7043e-13, -5.6376e-16),
    5: (0.0, 1.8895e-05, 4.8637e-08, 1.3779e-10, -1.8314e-12, -2.7882e-15),
    8: (0.0, 3.3176e-05, 5.3118e-08, 2.8185e-09, -1.0321e-11, -7.5073e-14),
    15: (0.0, 9.5143e-06, 5.331e-07, -1.6704e-08, 2.3059e-10, -2.6914e-14),
    17: (0.0, 2.8288e-09, -5.6729e-08, 4.9027e-09, -2.6465e-11, -8.4998e-15),
    18: (0.0, -1.9642e-05, -1.292e-07, 2.7558e-09, 6.7847e-12, -1.4025e-13),
}  # fmt: skip


def rows(d4, d8, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (31.742, 1.6, 1.84666),  # 1
        (24.282, 0.5, None),
        (27.548, 5.0, 1.5168),
        (490.045, d4, None),
        (-50.651, 1.4, 1.807),  # 5
        (13.245, 0.5, None),
        (13.812, 4.5, 1.78472),
        (145.647, d8, None),
        (INF, 11.0, 1.5168),
        (INF, 0.2, None),  # 10
        (INF, 0.5, None),
        (24.201, 1.735, 1.84666),
        (14.492, 0.3, None),
        (14.66, 4.7, 1.51728),
        (-20.5, 0.2, None),  # 15
        (INF, d16, None),
        (-52.987, 4.1, 1.84666),
        (-23.222, 3.3, None),
        (-13.947, 1.302, 1.744),
        (212.239, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6002526A/embodiment-1")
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
