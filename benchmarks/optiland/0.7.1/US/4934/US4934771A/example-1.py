"""Infrared lens with strong barrel distortion, 102 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-0.069, 3.87e-08, -5.1e-11),
    5: (17.584, 7.44e-08, -2.52e-11),
    7: (-528.22, 1.56e-08, -1.35e-11),
    9: (-53.168, 1.85e-08, -3.66e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (84.23, 4.068, 4.003),  # 1
    (128.487, 52.2, None),
    (249.115, 2.034, 4.003),
    (48.027, 30.368, None),
    (116.812, 3.543, 4.003),  # 5
    (578.351, 19.447, None),
    (137.129, 3.27, 4.003),
    (11710.466, 18.266, None),
    (-14.77, -0.951, 4.003),
    (35.674, -0.433, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4934771A/example-1")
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
