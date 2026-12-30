"""Zoom lens, 17 elements, 40.8 to 147 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d27, d29, d33
    1: (1.5, 25.417, 1.5, 3.4776, 13.4987),
    2: (41.2615, 1.5, 3.517, 32.9593, 10.112),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -1.1681e-05, -6.9531e-09, 7.85e-12),
    21: (0.0, 5.8382e-08, -1.6466e-10, -7.4745e-13),
    28: (0.0, 1.7112e-06, -5.3162e-09, 0.0),
    29: (0.0, -1.631e-06, -1.7956e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d27, d29, d33):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (105.4432, 2.4, 1.85026),  # 1
        (73.5728, 8.379, 1.497),
        (-383.7411, 0.15, None),
        (94.5553, 4.286, 1.603),
        (289.6284, d5, None),  # 5
        (93.6811, 2.0, 1.83481),
        (27.3524, 5.724, None),
        (-61.7968, 1.8, 1.48749),
        (30.7192, 5.169, 1.84666),
        (738.277, 3.915, None),  # 10
        (-38.1621, 2.0, 1.762),
        (-154.2096, d12, None),
        (40.1727, 6.046, 1.804),
        (-257.1582, 0.15, None),
        (26.7593, 8.42, 1.43875),  # 15
        (-113.3976, 0.569, None),
        (-102.0, 1.8, 1.90366),
        (33.827, 4.447, None),
        (INF, 1.5, None),
        (53.0521, 2.282, 1.7432),  # 20
        (113.0112, 0.15, None),
        (28.9682, 4.305, 1.64),
        (149.0277, 0.15, None),
        (44.8443, 1.6, 1.90366),
        (20.3711, 5.252, None),  # 25
        (27.3174, 6.191, 1.72916),
        (-76.1282, d27, None),
        (-2331.1195, 1.2, 1.8061),
        (22.9849, d29, None),
        (-139.576, 1.6, 1.51633),  # 30
        (45.7459, 2.294, None),
        (56.5885, 4.072, 1.90366),
        (-75.5666, d33, None),
        (INF, 15.2, None),
        (INF, 4.0, 1.51633),  # 35
        (INF, 0.8, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9563106B2/example-1")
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
print(json.dumps(out))
