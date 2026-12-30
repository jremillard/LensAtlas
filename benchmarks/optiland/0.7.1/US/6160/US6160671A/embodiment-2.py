"""Wide-angle lens, 9 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.06463, 0.061011, -0.0048269, 0.00080674, 1.6999e-05),
    2: (0.0, 0.065214, -0.0019858, -0.00026216, -6.3695e-07),
    11: (1.4452, -0.026432, -0.00062042, 1.9473e-05, 1.5208e-07),
    12: (-0.88742, 0.090897, 0.00061896, -3.4268e-05, -1.3635e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-6.816, 0.306, 1.50918),  # 1
    (-5.418, 0.108, None),
    (2.39, 0.184, 1.62041),
    (1.115, 0.52, None),
    (7.061, 0.153, 1.62041),  # 5
    (1.231, 1.256, None),
    (11.193, 0.134, 1.48749),
    (1.628, 0.525, 1.67003),
    (-2.414, 0.337, None),
    (INF, 0.891, None),  # 10
    (-2.567, 0.23, 1.50918),
    (-2.445, 0.145, None),
    (-2.414, 0.142, 1.84666),
    (2.296, 0.566, 1.5168),
    (-1.761, 0.008, None),  # 15
    (7.551, 0.511, 1.7725),
    (-2.063, 0.849, None),
    (INF, 2.105, 1.5168),
    (INF, -0.001405491, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6160671A/embodiment-2")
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
