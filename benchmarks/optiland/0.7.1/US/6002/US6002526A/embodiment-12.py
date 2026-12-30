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

POSITIONS = {  # d4, d6, d8, d16, d20
    1: (2.742, 0.6, 9.0, 22.402, 8.362774),
    2: (18.842, 0.5, 6.415, 10.11, 38.255149),
    3: (35.942, 0.4, 0.343, 2.5, 73.96653),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.2006e-06, 1.0019e-08, -1.5432e-10, 8.7068e-13, -1.8822e-15),
    5: (0.0, 1.1981e-05, 9.5862e-08, -3.5274e-10, 4e-13, -2.7882e-15),
    8: (0.0, 2.6958e-05, 1.2717e-07, 2.1752e-09, -1.2868e-11, -7.5334e-15),
    15: (0.0, 1.1975e-05, 4.4166e-07, -1.6895e-08, 2.3014e-10, -3.0346e-14),
    17: (0.0, 4.3308e-06, -4.3065e-08, 4.69e-09, -2.8395e-11, 2.765e-15),
    18: (0.0, -2.1928e-05, -1.0845e-07, 2.7548e-09, 3.34e-12, -1.3394e-13),
}  # fmt: skip


def rows(d4, d6, d8, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (31.001, 1.8, 1.84666),  # 1
        (23.751, 0.6, None),
        (27.548, 5.0, 1.5168),
        (531.019, d4, None),
        (-59.876, 1.4, 1.807),  # 5
        (13.245, d6, None),
        (13.812, 4.6, 1.78472),
        (93.114, d8, None),
        (INF, 11.0, 1.5168),
        (INF, 0.5, None),  # 10
        (INF, 0.5, None),
        (23.16, 1.735, 1.84666),
        (14.006, 0.3, None),
        (14.462, 4.7, 1.51728),
        (-20.569, 0.2, None),  # 15
        (INF, d16, None),
        (-72.545, 4.5, 1.84666),
        (-23.84, 3.3, None),
        (-13.713, 1.302, 1.744),
        (119.969, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6002526A/embodiment-12")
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
