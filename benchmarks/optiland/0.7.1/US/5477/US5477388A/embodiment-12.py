"""Camera lens, 10 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4
    2: (-0.57, 9.9719e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (214.393, 6.161, 1.63246),  # 1
    (49.452, 31.626, None),
    (324.095, 9.858, 1.80411),
    (65.635, 62.02, 1.66755),
    (-102.654, 8.215, 1.58913),  # 5
    (-774.419, 0.411, None),
    (131.479, 36.555, 1.56883),
    (-5039.657, 15.813, None),
    (253.995, 32.037, 1.67003),
    (-176.61, 10.268, 1.7847),  # 10
    (133.906, 10.884, None),
    (-361.549, 12.322, 1.60311),
    (-96.53, 0.821, None),
    (4517.619, 11.09, 1.58913),
    (-227.13, 0.411, None),  # 15
    (636.648, 8.625, 1.56384),
    (-817.92, 158.852, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5477388A/embodiment-12")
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
