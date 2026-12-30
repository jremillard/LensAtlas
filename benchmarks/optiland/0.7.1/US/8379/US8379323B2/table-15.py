"""Miniature camera lens, 6 elements, 4.48 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.557418, 0.0208342, 0.0315755, -0.0452962, 0.060101, -0.0307497, 0.0052095, 0.0),
    2: (-1.0, -0.0252377, 0.0572343, -0.0165851, -0.0879197, 0.119764, -0.0498156, 0.0),
    4: (-4.23235, -0.0888907, 0.150429, -0.147713, 0.104206, -0.105664, 0.0844373, 0.0),
    5: (-1.0, -0.0689826, 0.124953, -0.115198, 0.0583567, 0.0310189, -0.000502271, 0.0),
    6: (3.0, -0.183741, 0.0972169, -0.243416, 0.21969, -0.0252002, 0.000249912, 0.0),
    7: (-1.0, -0.194096, 0.126503, -0.107748, 0.0782111, -0.00367866, -0.0056872, 0.0),
    8: (-1.0, -0.168995, 0.0875257, 0.00114841, -0.0202497, 0.00836953, -0.00189176, 0.0),
    9: (-40.469, -0.100854, 0.011929, 0.00248297, -0.000616442, -1.81545e-05, 0.0, 0.0),
    10: (-42.9019, -0.0934066, 0.00953857, 0.00273992, 0.000281979, -0.000100438, 0.0, 0.0),
    11: (-0.655485, 0.0562261, -0.0284939, 0.0342447, -0.011076, 0.00124749, -1.85043e-05, 0.0),
    12: (-1.94814, 0.0697433, -0.0350798, 0.00831528, -0.000645311, 4.29667e-05, -5.70028e-06, -7.77512e-07),
    13: (-1.0, 0.0326005, -0.0208667, 0.00340822, -8.19043e-05, -3.42784e-05, -3.82262e-07, 4.47854e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.57154, 0.694, 1.544),  # 1
    (19.2308, 0.068, None),
    (INF, 0.044, None),
    (15.6365, 0.264, 1.65),
    (3.3649, 0.45, None),  # 5
    (-5.6645, 0.338, 1.634),
    (-12.6894, 0.124, None),
    (6.7877, 0.449, 1.544),
    (3.4798, 0.2, None),
    (4.509, 0.728, 1.535),  # 10
    (-1.42479, 0.473, None),
    (-0.98762, 0.375, 1.535),
    (-11.3636, 0.4, None),
    (INF, 0.3, 1.517),
    (INF, 0.333, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8379323B2/table-15")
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
