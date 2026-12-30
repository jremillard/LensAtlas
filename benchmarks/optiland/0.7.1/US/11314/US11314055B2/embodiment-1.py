"""Miniature camera lens, 6 elements, 3.433 mm, f/1.8. Optiland 0.7.1.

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
    1: (0.87381, -0.0031116, -0.0004149, 0.037159, -0.049957, 0.033032, 0.0, 0.0),
    2: (-22.483, -0.1967, 0.4638, -0.59181, 0.45686, -0.15109, 0.0, 0.0),
    3: (1.1429, -0.32016, 0.35717, -0.27901, -0.020101, 0.20465, -0.1252, 0.0),
    4: (-0.32305, -0.10038, 0.017628, 0.15567, -0.31104, 0.25778, -0.092324, 0.0),
    5: (67.503, -0.040646, -0.032498, -0.0422, 0.059622, -0.067143, 0.0, 0.0),
    6: (-32.383, -0.12777, 0.069532, -0.061152, -0.20026, 0.35569, -0.24624, 0.066348),
    7: (7.4332, -0.3848, 0.29294, -0.24103, -0.019698, 0.14029, -0.049209, 0.0),
    8: (-11.399, -0.24244, 0.2671, -0.26359, 0.16953, -0.067845, 0.017158, -0.0021593),
    9: (-73.645, -0.089673, 0.072231, -0.027339, -0.0044408, 0.0071622, -0.0015479, 0.0),
    10: (-3.5524, -0.13449, 0.11863, -0.10063, 0.058941, -0.015897, 0.0016455, -2.5283e-05),
    11: (-63.892, -0.17073, 0.083685, -0.028024, 0.0067742, -0.0010237, 8.439e-05, -2.8991e-06),
    12: (-4.8623, -0.07556, 0.032469, -0.0096099, 0.0018289, -0.00022231, 1.5493e-05, -4.609e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.935, 0.41, 1.5445),  # 1
    (3.641, 0.066, None),
    (2.07, 0.317, 1.6614),
    (1.932, 0.332, None),
    (10.166, 0.466, 1.5445),  # 5
    (23.334, 0.147, None),
    (4.014, 0.264, 1.6355),
    (2.242, 0.083, None),
    (12.816, 1.032, 1.5445),
    (-1.296, 0.5, None),  # 10
    (3.086, 0.449, 1.5352),
    (0.973, 0.555, None),
    (INF, 0.21, 1.5168),
    (INF, 0.168, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11314055B2/embodiment-1")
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
