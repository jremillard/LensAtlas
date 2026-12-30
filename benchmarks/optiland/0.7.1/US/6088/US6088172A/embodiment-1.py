"""Camera lens, 5 elements, 23.6 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.232101, -0.0001097335, 3.275809e-06, -1.028661e-09, -2.807342e-10),
    2: (0.024925, -4.840651e-05, 2.453583e-06, 2.91414e-08, -6.199666e-10),
    9: (-0.4610933, -0.000164555, -4.033511e-06, -2.632035e-08, -1.186941e-10),
    10: (-0.203088, 2.849651e-06, -7.140121e-06, 4.212446e-08, 1.189653e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-22.435, 1.0, 1.58913),  # 1
    (-30.472, 0.1, None),
    (10.73, 3.3, 1.7725),
    (-83.201, 0.32, None),
    (-45.771, 0.81, 1.78471),  # 5
    (16.247, 2.79, None),
    (29.695, 2.0, 1.80501),
    (-40.261, 7.62, None),
    (-5.015, 1.1, 1.49023),
    (-8.229, 7.126558, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6088172A/embodiment-1")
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
