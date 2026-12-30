"""Miniature camera lens, 7 elements, 3.9 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 2.52018

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.002879571, 0.001135722, 0.00317425, -0.008396044, 0.002175425, 0.0007198892, -0.000720663, 0.0, 0.0),
    3: (0.0, -0.09063926, 0.01798202, -0.03042054, 0.1606866, -0.2114925, 0.1128694, -0.02195085, 0.0, 0.0),
    4: (3.57987, -0.08784637, -0.04313097, 0.06532477, 0.1257429, -0.2310505, 0.1328762, -0.02547925, 0.0, 0.0),
    5: (-1.433916, 0.02208839, -0.1809259, 0.3943992, -0.474336, 0.3524512, -0.1585439, 0.03302828, 0.0, 0.0),
    6: (0.0, 0.01616469, -0.1558701, 0.1345622, -0.1723786, 0.08701926, -0.0144819, 0.0, 0.0, 0.0),
    7: (0.0, 0.08096085, -0.3934715, 0.8535627, -1.231386, 0.9451489, -0.362748, 0.05497897, 0.0, 0.0),
    8: (0.0, -0.0001475449, -0.2553176, 0.6907474, -0.8857353, 0.5836128, -0.1794432, 0.01827355, 0.0, 0.0),
    9: (0.0, -0.1333043, 0.1205376, -0.2788012, 0.3707915, -0.2675485, 0.1064185, -0.01756349, 0.0, 0.0),
    10: (0.0, -0.1969999, 0.2771811, -0.2642428, 0.1288321, -0.04710746, 0.03246398, -0.02390043, 0.008775803, -0.00117),
    11: (0.0, -0.3011957, 0.1763174, 0.1280361, -0.3690965, 0.3434844, -0.177571, 0.05386505, -0.008926465, 0.0006213651),
    12: (-9.5, 0.05031873, -0.1850231, 0.2797289, -0.2629355, 0.1367848, -0.04116516, 0.007410329, -0.0007711893, 3.695076e-05),
    13: (-6.5, 0.2229059, -0.1865637, 0.1427901, -0.11266, 0.05868841, -0.01798205, 0.003164477, -0.000298096, 1.174215e-05),
    14: (0.0, -0.2694439, 0.1939521, -0.1139643, 0.05925362, -0.02163025, 0.004964881, -0.0006819106, 5.127354e-05, -1.630154e-06),
    15: (-5.996438, -0.1476702, 0.1069773, -0.05883388, 0.02255227, -0.005774777, 0.0009612594, -0.0001000253, 5.935884e-06, -1.54346e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.407, None),  # 1
    (1.862, 0.6911, 1.544),
    (5.9743, 0.0351, None),
    (4.3552, 0.22, 1.661),
    (3.5663, 0.414, None),  # 5
    (14.5691, 0.23, 1.671),
    (11.2601, 0.0996, None),
    (18.7418, 0.4357, 1.535),
    (17.3784, 0.229, None),
    (4.362, 0.2642, 1.614),  # 10
    (2.5984, 0.1094, None),
    (2.3507, 0.5592, 1.535),
    (-2.9168, 0.3097, None),
    (11.0, 0.4294, 1.535),
    (1.2455, 0.25, None),  # 15
    (INF, 0.21, 1.517),
    (INF, 0.5252, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11635587B2/example-4")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=38.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
