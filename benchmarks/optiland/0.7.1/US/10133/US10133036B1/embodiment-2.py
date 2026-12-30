"""Miniature camera lens, 7 elements, 3.877 mm, f/1.901. Optiland 0.7.1.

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
    1: (-0.87065, -0.0085106, 0.03085, -0.093548, 0.17114, -0.17765, 0.096459, -0.021063),
    2: (13.797, -0.16145, 0.11784, -0.0096733, -0.18219, 0.22901, -0.11688, 0.012872),
    3: (12.074, -0.28041, 0.25358, -0.034457, -0.30254, 0.30824, -0.10509, -0.0025514),
    4: (7.295, -0.17318, 0.12079, -0.035486, -0.056943, -0.36588, 0.65194, -0.31656),
    5: (12.069, -0.092231, -0.033803, 0.29847, -1.4132, 2.4882, -2.2152, 0.7956),
    6: (0.0, -0.066879, -0.040681, -0.019277, -0.019334, -0.014758, 0.0014655, 0.010741),
    7: (0.0, -0.014784, -0.0060961, 0.009617, 0.015797, 0.0075797, -0.00014459, -0.0036225),
    8: (-92.073, -0.10661, 0.11987, -0.13912, 0.02161, 0.17183, -0.1591, 0.047792),
    9: (-22.46, -0.32541, 0.32465, -0.35264, 0.32293, -0.25675, 0.14599, -0.037873),
    10: (-96.723, -0.2205, 0.023855, 0.20178, -0.33305, 0.26604, -0.10249, 0.015018),
    11: (-3.7854, -0.014975, -0.12296, 0.1404, -0.12311, 0.064204, -0.017203, 0.0018116),
    12: (-15.454, 0.085008, -0.0051084, -0.048233, 0.029438, -0.0080377, 0.0010609, -5.551e-05),
    13: (1.7935, -0.24156, 0.19582, -0.089216, 0.025484, -0.0043184, 0.00039637, -1.5186e-05),
    14: (-16.53, -0.15174, 0.098472, -0.046048, 0.012952, -0.0021027, 0.00018207, -6.4229e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.147, 0.508, 1.78),  # 1
    (4.195, 0.064, None),
    (3.867, 0.196, 1.6614),
    (2.901, 0.287, None),
    (4.991, 0.227, 1.5435),  # 5
    (12.884, 0.095, None),
    (-15.984, 0.296, 1.5435),
    (-5.596, 0.314, None),
    (6.511, 0.219, 2.0316),
    (3.836, 0.272, None),  # 10
    (4.15, 0.44, 1.5435),
    (-2.547, 0.389, None),
    (-5.014, 0.249, 1.5348),
    (1.975, 0.3, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.59, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10133036B1/embodiment-2")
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
