"""Zoom lens, 14 elements, 9.15 to 35.557 mm, f/2 to 2.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d12, d13, d19, d26, d32
    1: (1.0, 26.727, 8.926, 7.315, 1.7, 1.150243),
    2: (15.319, 12.42, 6.259, 7.49, 4.185, 1.138753),
    3: (24.716, 2.996, 1.5, 9.724, 6.718, 1.13376),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -1.0199e-05, 4.9619e-08, -2.0009e-09, 2.8851e-11),
    26: (0.0, 1.6728e-05, 3.4245e-09, 5.9269e-11, -9.6705e-13),
}  # fmt: skip


def rows(d5, d12, d13, d19, d26, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (88.0125, 2.5, 1.84666),  # 1
        (44.3193, 8.3442, 1.618),
        (328.6587, 0.15, None),
        (42.6643, 6.1864, 1.7725),
        (143.0811, d5, None),  # 5
        (100.6, 1.8, 1.7725),
        (12.1553, 6.6743, None),
        (341.4398, 1.9748, 1.84666),
        (41.429, 1.9964, None),
        (-94.034, 1.4, 1.48749),  # 10
        (16.5906, 4.4572, 1.80518),
        (161.9209, d12, None),
        (INF, d13, None),
        (36.7198, 2.6818, 1.84666),
        (-85.9268, 0.1868, None),  # 15
        (42.6236, 2.5522, 1.6935),
        (-95.6892, 0.1, None),
        (-669.3908, 1.0, 1.77922),
        (27.874, d19, None),
        (-14.5037, 1.0, 1.80518),  # 20
        (44.2454, 3.8729, 1.618),
        (-25.8216, 0.1, None),
        (76.0994, 4.1032, 1.618),
        (-25.8258, 0.1, None),
        (161.0207, 3.3312, 1.6935),  # 25
        (-33.5898, d26, None),
        (INF, 24.0, 1.51633),
        (INF, 1.0, None),
        (INF, 1.57, 1.54771),
        (INF, 1.0, None),  # 30
        (INF, 0.8, 1.523),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6646814B2/example-2")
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
