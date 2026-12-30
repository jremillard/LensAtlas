"""Zoom lens, 16 elements, 7.26 to 74.752 mm, f/2.8 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d13, d16, d21, d24, d29
    1: (1.60767, 44.71134, 17.18153, 1.5, 9.89355, 4.61028),
    2: (32.04855, 12.27559, 8.38526, 11.41739, 6.80745, 6.57526),
    3: (59.57895, 2.02865, 1.03922, 21.29066, 4.59258, 6.26289),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -1.7426e-05, -6.5228e-08, 2.7392e-10, -7.9412e-13),
    17: (0.0, -1.6148e-05, 6.2346e-09, -1.2987e-10, 1.1435e-12),
    25: (0.0, -1.7043e-05, -3.256e-08, 2.8184e-10, -1.6473e-12),
}  # fmt: skip


def rows(d6, d13, d16, d21, d24, d29):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (128.7222, 2.6, 1.84666),  # 1
        (76.5762, 0.199, None),
        (79.694, 6.4626, 1.497),
        (-2955.9452, 0.2, None),
        (67.1272, 5.0669, 1.6968),  # 5
        (263.8928, d6, None),
        (380.2582, 1.7, 1.7725),
        (15.9616, 8.7181, None),
        (-59.9828, 1.5, 1.6935),
        (-301.9443, 3.8167, None),  # 10
        (-20.5627, 1.179, 1.48749),
        (-59.0207, 5.1126, 1.84666),
        (-30.2745, d13, None),
        (-15.4364, 1.3, 1.7725),
        (-18.6107, 1.1009, None),  # 15
        (INF, d16, None),
        (25.8357, 5.4824, 1.497),
        (-58.3524, 1.9683, None),
        (67.345, 1.101, 1.8061),
        (19.5738, 5.122, 1.497),  # 20
        (-40.5031, d21, None),
        (-94.9007, 0.9, 1.51633),
        (13.4666, 3.4715, 1.84666),
        (17.9806, d24, None),
        (20.761, 4.5646, 1.497),  # 25
        (-34.2142, 0.15, None),
        (513.7109, 4.4703, 1.618),
        (-17.811, 1.0, 1.84666),
        (-83.6823, d29, None),
        (INF, 16.0, 1.51633),  # 30
        (INF, 1.0, None),
        (INF, 2.6, 1.54771),
        (INF, 1.0, None),
        (INF, 0.75, 1.51633),
        (INF, 1.24, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6594087B2/example-24")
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
