"""Miniature camera lens, 7 elements, 4.052 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (1.6181, -0.019511, -0.02212, -0.00072034, -0.0011529, -0.0040356, -0.0016161, 0.0019678),
    3: (0.31509, -0.032503, 0.0092213, -0.0040771, 0.023721, -0.0021508, 0.0, 0.0),
    4: (0.0, 0.00091679, 0.017307, -0.0073138, 0.014565, -0.0029828, 0.0, 0.0),
    5: (-80.945, 0.072908, 0.012514, -0.00024013, 0.0063297, -0.001079, -0.0033576, 0.00097619),
    6: (0.0, -0.032922, 0.0012423, 0.0054168, 0.0089444, -0.001771, 0.0, 0.0),
    7: (-66.873, -0.064406, 0.0070061, 0.010226, 0.0049371, -0.003255, -0.001606, 0.0010331),
    8: (0.0, -0.033742, -0.02006, 0.021627, -0.0091801, -0.0063623, 0.002911, 0.00019904),
    9: (0.0, -0.085542, -0.02288, -0.027818, 0.013757, 0.0015279, -0.0028806, -0.0010342),
    10: (15.59, -0.066648, -0.0090663, 0.0025041, 0.00048732, 0.00090162, 0.0, 0.0),
    11: (6.868, -0.038233, 0.032597, -0.0095062, -0.00057577, 0.00090123, 0.0, 0.0),
    12: (-3.5695, -0.071713, 0.016504, -0.0018294, 0.00022799, -1.3706e-05, 0.0, 0.0),
    13: (-0.97539, -0.02235, 0.00062844, 0.00019561, 5.4982e-05, -8.7801e-06, 0.0, 0.0),
    14: (-4.8744, -0.013835, 0.0016664, -0.00016027, 1.1847e-05, -5.2006e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.214, 0.215, 1.7847),  # 1
    (1.722, 0.096, None),
    (2.3, 0.5, 1.5441),
    (-47.414, 0.097, None),
    (20.668, 0.5, 1.5441),  # 5
    (-82.457, 0.097, None),
    (33.147, 0.456, 1.6713),
    (-157.496, 0.444, None),
    (98.347, 0.25, 1.6713),
    (7.419, 0.308, None),  # 10
    (-5.074, 0.95, 1.5441),
    (-0.94, 0.02, None),
    (6.445, 0.733, 1.5441),
    (0.88, 0.882, None),
    (INF, 0.167, 1.5168),  # 15
    (INF, 0.315, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10222590B1/table-1")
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
