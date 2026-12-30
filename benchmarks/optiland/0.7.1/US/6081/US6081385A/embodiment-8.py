"""Zoom lens, 6 elements, 22.55 to 85.5 mm, f/5.7 to 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (2.3, 9.766, 5.201732),
    2: (6.509, 4.567, 22.16783),
    3: (13.187, 0.9, 58.62077),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, -0.00014711401, 1.6477938e-05, -1.1836071e-06, 9.4016093e-08, -4.8532319e-09, 1.3326931e-10, -1.4371726e-12),
    4: (0.0, -0.00016970229, 1.1526026e-05, 6.8195112e-07, -1.118407e-07, 6.4807651e-09, -1.8229382e-10, 2.1235723e-12),
    5: (0.0, 0.00076229639, 5.2030073e-05, -8.0023801e-06, 1.2270021e-06, -1.1221755e-07, 5.23761e-09, -9.8264545e-11),
    6: (0.0, 0.0014751246, 0.000111694, -1.2075263e-05, 5.4081907e-07, 1.4870778e-07, -1.9029104e-08, 6.7678056e-10),
    9: (0.0, 0.00011906452, 3.8827966e-06, -5.27202e-07, 3.3061693e-08, -1.4803086e-09, 0.0, 0.0),
    10: (0.0, 0.0007610548, 1.1344512e-05, -7.2820495e-07, 1.4320216e-08, -1.4215364e-10, 2.2707569e-12, -2.1645474e-14),
    11: (0.0, 0.00052908451, 1.9071231e-06, -3.2979307e-07, 2.5443243e-08, -9.7012324e-10, 1.619683e-11, -9.4293353e-14),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-34.707, 0.698, 1.7985),  # 1
        (-48.01, 0.1, None),
        (11.652, 1.598, 1.48749),
        (21.202, d4, None),
        (-23.909, 1.3, 1.54814),  # 5
        (-31.355, 1.0, None),
        (INF, 1.59, None),
        (-16.914, 3.11, 1.48749),
        (-5.836, d9, None),
        (-7.988, 1.75, 1.48749),  # 10
        (-7.924, 0.938, None),
        (-8.595, 0.65, 1.58313),
        (-83.087, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081385A/embodiment-8")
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
