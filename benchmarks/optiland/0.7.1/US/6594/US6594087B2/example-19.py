"""Zoom lens, 16 elements, 7.15436 to 50.05002 mm, f/2.0482 to 2.5012. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d13, d14, d19, d24, d31
    1: (1.375, 53.62605, 23.19509, 7.0058, 1.19821, -0.0002741087),
    2: (23.10024, 19.09389, 10.31787, 12.70882, 7.5545, 0.0007942965),
    3: (44.56543, 6.13762, 3.56923, 18.49477, 9.33878, 0.003131536),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00014335, 3.6008e-07, -1.5707e-09, 0.0),
    15: (0.0, -8.3514e-06, -6.4776e-10, -1.3217e-11, 0.0),
    24: (0.0, 2.1082e-05, 9.2526e-08, -1.4509e-09, 6.86e-12),
}  # fmt: skip


def rows(d5, d13, d14, d19, d24, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (102.8951, 2.2, 1.84666),  # 1
        (61.5389, 11.0, 1.497),
        (-641.2805, 0.275, None),
        (51.418, 6.1875, 1.6968),
        (146.6226, d5, None),  # 5
        (148.722, 1.901, 1.834),
        (15.196, 8.25, None),
        (-17.1556, 1.65, 1.8061),
        (15.0399, 2.0625, None),
        (58.8129, 3.4375, 1.68893),  # 10
        (-74.315, 0.2062, None),
        (241.0544, 4.8125, 1.68893),
        (-21.383, d13, None),
        (INF, d14, None),
        (37.4279, 3.4375, 1.497),  # 15
        (-462.8778, 0.2062, None),
        (15.8702, 5.5, 1.59551),
        (79.4628, 1.375, 1.8061),
        (14.4884, d19, None),
        (26.6553, 4.125, 1.834),  # 20
        (147.2888, 0.4125, None),
        (142.7176, 1.375, 1.84666),
        (17.8989, 6.1875, 1.497),
        (-22.9886, d24, None),
        (INF, 23.375, 1.51633),  # 25
        (INF, 1.375, None),
        (INF, 2.2, 1.54771),
        (INF, 1.375, None),
        (INF, 1.0313, 1.523),
        (INF, 3.2468, None),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6594087B2/example-19")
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
