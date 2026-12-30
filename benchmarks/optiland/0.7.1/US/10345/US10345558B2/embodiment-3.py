"""Miniature camera lens, 6 elements, 4.126 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0856, 0.010485, 0.025578, -0.033826, -0.010989, 0.091784, -0.059123, 0.0),
    3: (0.0, -0.0024744, 0.15863, -0.15692, 0.024844, 0.049796, -0.049869, 0.0),
    4: (-30.092, -0.059958, 0.081906, 0.048353, -0.17208, 0.044833, -0.0064308, 0.0),
    5: (-6.0042, -0.029221, 0.00099743, 0.1595, -0.2979, 0.17282, -0.036741, 0.0),
    6: (0.0, -0.028395, -0.054868, 0.0030889, 0.064614, -0.0027678, -0.011158, 0.0),
    7: (-15.47, -0.026262, -0.067003, 0.021464, 0.010147, 0.031533, 0.008394, 0.0),
    8: (0.0, -0.032003, -0.090086, 0.093739, -0.026288, 0.03565, 0.063949, -0.049096),
    9: (15.608, -0.17398, 0.019295, 0.038081, 0.033249, -0.010291, 0.0004224, 0.0010648),
    10: (-12.208, -0.061915, -0.040918, 0.10231, -0.044218, 0.00092237, 0.004736, -0.0026944),
    11: (-0.38223, 0.080596, -0.04132, 0.029049, 0.0091629, -0.004815, -0.0037156, 0.0013101),
    12: (-2.426, -0.17894, 0.09127, -0.065557, 0.038609, -0.012213, 0.0019056, -0.00011688),
    13: (-1.4931, -0.098572, 0.0314, -0.013426, 0.0044456, -0.00091056, 0.0001016, -4.6674e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.281, None),  # 1
    (1.815, 0.555, 1.535),
    (-18.25, 0.047, None),
    (2.438, 0.25, 1.636),
    (1.278, 0.291, None),  # 5
    (30.562, 0.392, 1.535),
    (-2.784, 0.216, None),
    (-1.847, 0.25, 1.535),
    (-4.958, 0.23, None),
    (-1.751, 0.302, 1.636),  # 10
    (-1.815, 0.1, None),
    (2.109, 1.0, 1.535),
    (2.363, 0.293, None),
    (INF, 0.21, 1.517),
    (INF, 1.034, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10345558B2/embodiment-3")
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
