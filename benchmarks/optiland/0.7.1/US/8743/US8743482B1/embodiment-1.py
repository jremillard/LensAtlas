"""Miniature camera lens, 6 elements, 4.05 mm, f/2.15. Optiland 0.7.1.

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
    2: (0.021718, -0.0051913, 0.022215, -0.051482, -0.0059448, 0.071311, -0.079772, 0.0),
    3: (3.0, -0.039825, 0.0050353, -0.077262, -0.012204, 0.047188, -0.020493, 0.0),
    4: (-18.058, -0.015116, 0.13457, -0.086758, -0.11515, 0.21814, -0.069782, 0.0),
    5: (-1.0, 0.062549, 0.11708, 0.031985, -0.19542, 0.24263, -0.064119, 0.0),
    6: (0.13131, -0.18557, 0.042769, -0.00068506, -0.10213, 0.043757, 0.0010394, 0.0),
    7: (3.0, -0.12876, 0.0066064, -0.04338, -0.010349, 0.010811, -0.00016154, 0.0),
    8: (1.6742, -0.12394, 0.0018591, 0.0090964, -0.047428, -0.019387, 0.090085, -0.039867),
    9: (0.81817, -0.11767, 0.018986, 0.0078339, 0.022227, -0.0046067, -0.0027538, 0.00021404),
    10: (-4.3944, -0.071436, -0.1338, 0.1917, -0.056516, -0.012708, 0.0045799, 0.00040935),
    11: (-0.59382, 0.060491, -0.053842, 0.019686, 0.0102, -0.0025481, -0.0024793, 0.00070449),
    12: (-30.0, -0.17256, 0.072724, -0.04185, 0.020935, -0.0058621, 0.00085267, -5.0967e-05),
    13: (-6.8342, -0.064734, 0.025577, -0.0091515, 0.0023031, -0.00038261, 3.5683e-05, -1.3416e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.292, None),  # 1
    (1.517, 0.546, 1.544),
    (7.235, 0.19, None),
    (-2.698, 0.235, 1.64),
    (-8.562, 0.214, None),  # 5
    (2.872, 0.423, 1.544),
    (4.706, 0.305, None),
    (-6.522, 0.483, 1.544),
    (-2.27, 0.278, None),
    (-1.197, 0.265, 1.64),  # 10
    (-1.536, 0.238, None),
    (2.515, 0.844, 1.544),
    (1.352, 0.5, None),
    (INF, 0.2, 1.517),
    (INF, 0.281, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8743482B1/embodiment-1")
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
