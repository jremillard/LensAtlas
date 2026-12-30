"""Miniature camera lens, 5 elements, 3.76 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.6612, -0.023782, 0.0044425, -0.14465, 0.0062409, 0.18464, -0.22589, 0.0),
    3: (20.0, -0.13432, 0.047175, -0.033841, -0.026105, -0.0049061, -0.053215, 0.0),
    4: (-90.0, -0.16818, 0.26265, 0.080013, -0.21387, -0.092526, 0.15134, 0.0),
    5: (-4.3182, -0.15689, 0.34864, -0.15802, 0.086585, -0.12616, 0.024479, 0.0),
    6: (20.0, -0.14393, -0.15927, 0.78238, -1.8006, 2.833, -1.9326, 0.37936),
    7: (1.7734, -0.04406, -0.037431, 0.070496, 0.10857, -0.0033551, -0.028534, 0.0),
    8: (-3.9354, -0.11184, 0.042497, 0.17356, -0.092556, -0.018278, 0.0023662, 0.0037245),
    9: (-0.77155, 0.10195, -0.01967, 0.041763, 0.0171, -0.0065421, -0.0065733, 0.00047164),
    10: (-14.727, -0.21297, 0.1572, -0.12243, 0.076052, -0.02648, 0.0046435, -0.00032436),
    11: (-6.9782, -0.091627, 0.046208, -0.022337, 0.0078448, -0.001761, 0.00022277, -1.1815e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.139, None),  # 1
    (1.72, 0.471, 1.544),
    (-74.074, 0.136, None),
    (5.045, 0.22, 1.64),
    (2.026, 0.318, None),  # 5
    (-41.52, 0.329, 1.544),
    (-2.749, 0.358, None),
    (-0.761, 0.266, 1.634),
    (-1.04, 0.12, None),
    (1.622, 0.927, 1.53),  # 10
    (1.545, 0.6, None),
    (INF, 0.11, 1.514),
    (INF, 0.722, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8736978B2/embodiment-3")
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
