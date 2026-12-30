"""Miniature camera lens, 6 elements, 3.91 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-16.433, -0.0012564, -0.028934, 0.004916, -0.014817, 0.018332, -0.0026287, 0.0),
    2: (-21.638, -0.20448, 0.078371, 0.041972, -0.062142, 0.040913, -0.0038068, 0.0),
    4: (-11.139, -0.14226, -0.036083, 0.13199, -0.05543, 0.00094418, -0.0061617, 0.0),
    5: (3.0, -0.066548, -0.24143, 0.40654, -0.35122, 0.15243, -0.030333, 0.0),
    6: (-20.861, 0.00020128, -0.090314, 0.13358, -0.13493, 0.047762, 0.0023146, 0.0),
    7: (-30.0, 0.017958, 0.11724, -0.23933, 0.18457, -0.076947, 0.016113, 0.0),
    8: (-12.794, -0.081229, 0.001307, -0.043926, -0.017818, 0.046462, -0.013866, 0.0),
    9: (-0.024886, -0.053882, -0.052392, 0.030304, -0.023647, 0.018895, -0.0054103, 6.5294e-05),
    10: (-5.2509, 0.0024521, -0.029928, -0.011122, 0.043561, -0.026949, 0.0062898, -0.00035448),
    11: (-3.0407, -0.097991, 0.033761, -0.040583, 0.036269, -0.01618, 0.004294, -0.00038793),
    12: (-1.0, -0.072744, -0.063693, 0.084935, -0.051562, 0.017897, -0.0034332, 0.00027762),
    13: (-4.9267, -0.053904, 0.015266, -0.0030991, 0.00029777, 7.3983e-07, -3.0031e-06, 1.9036e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.162, 0.368, 1.535),  # 1
    (3.702, 0.028, None),
    (INF, 0.084, None),
    (2.512, 0.574, 1.535),
    (-8.092, 0.141, None),  # 5
    (-2.327, 0.25, 1.64),
    (-11.733, 0.127, None),
    (1.969, 0.272, 1.535),
    (3.377, 0.501, None),
    (-1.806, 0.697, 1.514),  # 10
    (-0.984, 0.119, None),
    (4.294, 0.815, 1.535),
    (1.118, 0.7, None),
    (INF, 0.2, 1.517),
    (INF, 0.577, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8724237B2/embodiment-8")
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
