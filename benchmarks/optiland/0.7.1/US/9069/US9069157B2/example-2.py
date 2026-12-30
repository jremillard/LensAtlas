"""Projection zoom lens, 14 elements, 1 to 1.945 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d9, d11, d16, d28
    1: (0.0592, 0.0957, 1.0965, 0.0231, -4.20131e-05),
    2: (0.5466, 0.0984, 0.5739, 0.0557, -0.0001850028),
    3: (1.1071, 0.1218, 0.0227, 0.0229, -1.09076e-05),
}


def rows(d5, d9, d11, d16, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (3.2915, 0.0484, 1.8061),  # 1
        (1.1852, 0.1835, 1.60311),
        (10.5724, 0.0047, None),
        (1.2392, 0.1306, 1.48749),
        (3.0077, d5, None),  # 5
        (16.0064, 0.039, 1.7433),
        (1.0817, 0.0661, None),
        (-12.6567, 0.0562, 1.56732),
        (0.8777, d9, None),
        (1.1065, 0.0856, 1.7552),  # 10
        (7.7222, d11, None),
        (1.077, 0.0526, 1.72825),
        (0.8462, 0.0947, 1.48749),
        (-2.8719, 0.0047, None),
        (1.3856, 0.0658, 1.48749),  # 15
        (-5.0391, d16, None),
        (0.4421, 0.0804, 1.48749),
        (1.0312, 0.0261, None),
        (3.4903, 0.0546, 1.713),
        (0.9868, 0.0283, None),  # 20
        (0.5176, 0.1185, 1.69895),
        (0.2992, 0.0681, None),
        (2.2783, 0.039, 1.80518),
        (0.7238, 0.1381, None),
        (0.7811, 0.0702, 1.713),  # 25
        (-48.5974, 0.6797, None),
        (INF, 0.0468, 1.50847),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9069157B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
