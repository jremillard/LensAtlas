"""Miniature camera lens, 7 elements, 5.47 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-2.4463, 0.037137, 0.001949, -0.00902, 0.016917, -0.01817, 0.012372, -0.00523, 0.001251, -0.00013),
    5: (-4.7805, -0.01993, 0.01111, -0.00516, 0.002958, 5.1e-05, -0.00206, 0.001418, -0.00042, 4.84e-05),
    6: (50.0, -0.04689, 0.041506, -0.00609, -0.0134, 0.025065, -0.02387, 0.012932, -0.00375, 0.000458),
    7: (-13.6376, -0.01976, 0.04207, -0.03289, 0.064106, -0.09534, 0.093043, -0.05379, 0.016711, -0.00203),
    8: (-40.5147, -0.04383, -0.04387, 0.10116, -0.23882, 0.35368, -0.33501, 0.1991, -0.06709, 0.009738),
    9: (-99.0, -0.05593, -0.05939, 0.17114, -0.28395, 0.28633, -0.18584, 0.077322, -0.01887, 0.00204),
    10: (-99.0, -0.10436, -0.04604, 0.16277, -0.18424, 0.12016, -0.04783, 0.011181, -0.00141, 7.73e-05),
    11: (-99.0, -0.09263, -0.02173, 0.069058, -0.0511, 0.016883, 0.000688, -0.00267, 0.000868, -9.3e-05),
    12: (39.2646, 0.012115, -0.04757, 0.021437, -0.01082, 0.006652, -0.00279, 0.000661, -8e-05, 3.83e-06),
    13: (-6.7804, 0.043821, -0.05588, 0.020895, -0.00617, 0.002293, -0.00063, 9.86e-05, -7.9e-06, 2.52e-07),
    14: (-0.4196, -0.00484, -0.04813, 0.028869, -0.00768, 0.001188, -0.00011, 6.8e-06, -2.3e-07, 3.38e-09),
    15: (-9.1498, -0.04224, 0.007097, 0.0003, -0.00047, 0.000114, -1.4e-05, 1.04e-06, -4e-08, 6.41e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2, 1.52),  # 1
    (INF, 0.8382, None),
    (INF, -0.627, None),
    (2.025, 0.9155, 1.55),
    (11.3511, 0.1777, None),  # 5
    (24.9796, 0.3, 1.68),
    (4.9588, 0.4055, None),
    (32.3366, 0.3959, 1.55),
    (54.9026, 0.1834, None),
    (19.8411, 0.3543, 1.67),  # 10
    (26.149, 0.671, None),
    (36.6402, 0.7376, 1.55),
    (-2.0686, 0.3807, None),
    (-4.8804, 0.4877, 1.54),
    (2.1068, 0.7066, None),  # 15
    (INF, 0.21, 1.52),
    (INF, 0.3742, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11733484B2/table-9")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
