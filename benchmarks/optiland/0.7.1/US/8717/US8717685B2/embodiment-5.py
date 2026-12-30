"""Miniature camera lens, 6 elements, 3.45 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (1.0759, 0.026863, 0.0025826, 0.022007, -0.031875, 0.042006, 0.0, 0.0),
    3: (-1.0, -0.080097, 0.36776, -0.54269, 0.39632, -0.067759, 0.0, 0.0),
    4: (-10.476, -0.02378, -0.04056, -0.010662, 0.0065858, -0.013808, 0.0, 0.0),
    5: (-4.4907, -0.010494, -0.0451, 0.0322, -0.039406, 0.0093518, 0.0009485, 0.0),
    6: (-0.76008, -0.022086, 0.023824, -0.029224, -0.040165, 0.05261, -0.013158, 0.0),
    7: (-30.0, -0.15677, -0.060743, 0.045091, 0.074436, -0.08391, 0.024807, 0.0),
    8: (-7.0932, -0.062904, -0.30573, 0.75298, -0.64265, 0.2698, -0.047907, 0.0),
    9: (-0.80672, -0.059013, 0.005771, 0.22995, -0.22931, 0.10103, -0.017497, 0.0),
    10: (-9.0065, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (0.98634, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-20.449, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-4.0909, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.135, None),  # 1
    (2.949, 0.348, 1.544),
    (-93.153, 0.1, None),
    (1.442, 0.24, 1.607),
    (1.079, 0.295, None),  # 5
    (5.589, 0.861, 1.535),
    (-2.673, 0.174, None),
    (-0.934, 0.25, 1.64),
    (-1.961, 0.05, None),
    (1.101, 0.3, 1.535),  # 10
    (3.483, 0.661, None),
    (2.598, 0.32, 1.535),
    (1.258, 0.492, None),
    (INF, 0.3, 1.517),
    (INF, 0.31, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8717685B2/embodiment-5")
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
