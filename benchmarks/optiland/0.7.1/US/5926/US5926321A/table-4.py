"""Eyepiece, 6 elements, 21.19 mm, f/3.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-23.67701, -4.2937e-06, 1.188588e-07, 6.350464e-11, -1.612995e-12),
    6: (-348761.3, -2.130919e-05, 6.640323e-08, 2.901398e-10, -1.584292e-12),
    7: (612.7471, 5.684473e-05, 1.589315e-07, -1.886907e-09, 2.727891e-12),
    8: (-3.123111, 9.579332e-05, 5.536085e-08, -1.591694e-09, 2.295459e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 10.0, None),  # 1
    (-66.38709, 1.181056, 1.84666),
    (-87.12748, 4.872591, 1.88067),
    (-23.58734, 0.1997949, None),
    (-81.32221, 1.2532, 1.84666),  # 5
    (-1026.751, 0.1964757, None),
    (499.0782, 1.29165, 1.816),
    (-62.94417, 0.1969382, None),
    (28.96059, 16.88361, 1.883),
    (-44.28579, 1.260425, 1.92286),  # 10
    (27.88903, 8.843154, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5926321A/table-4")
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
