"""Zoom lens, 8 elements, 5.6611 to 13.0591 mm, f/2.8378 to 4.3575. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d21
    1: (1.39923, 6.1984, 6.1134, 2.40017, 0.82209, 1.19969),
    2: (3.84253, 3.75296, 3.74403, 5.01149, 0.57868, 1.19992),
    3: (6.19793, 1.39972, 1.39951, 6.43661, 1.49956, 1.1994),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00058448, -4.7903e-06, 3.0447e-08),
    3: (0.0, -0.00031814, -2.2382e-06, 6.3527e-08),
    5: (0.0, -0.00041561, 5.6431e-05, -2.4336e-07),
    6: (0.0, -0.0011787, 8.4597e-05, -5.4129e-06),
    10: (0.0, -0.00063435, -1.6391e-05, -7.1371e-07),
    11: (0.0, 1.9014e-05, -1.5643e-05, -2.0218e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-11.6796, 9.02, 1.58423),  # 1
        (INF, 0.165, None),
        (9.8371, 2.3, 1.6935),
        (529.3773, d4, None),
        (-12.8197, 0.8, 1.8061),  # 5
        (5.7072, 0.5, None),
        (8.1113, 2.1, 1.84666),
        (177.2938, d8, None),
        (INF, d9, None),
        (10.6507, 4.6389, 1.6935),  # 10
        (-9.214, 0.165, None),
        (9.0658, 2.09, 1.58913),
        (5717.298, 0.66, 1.84666),
        (4.9509, d14, None),
        (7.7937, 2.5, 1.51742),  # 15
        (22.2524, d16, None),
        (INF, 1.32, 1.51633),
        (INF, 1.4795, 1.54771),
        (INF, 0.33, None),
        (INF, 0.825, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995922B2/embodiment-4")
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
