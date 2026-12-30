"""Miniature camera lens, 6 elements, 4.183 mm, f/2. Optiland 0.7.1.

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
    1: (0.50693, -0.011225967, 0.008275544, -0.011638098, 0.013597078, -0.009959411, 0.003211763, -0.000228566),
    2: (1.1965, -0.017917688, -0.000693927, 0.002010762, 8.97599e-05, -0.009677745, 0.00701961, -0.002500364),
    3: (-17.36, 0.003542657, -0.048329598, -0.002882794, 0.033672524, -0.066939491, 0.031855171, -0.002905604),
    4: (8.1405, -0.06266171, -0.032962073, -0.035914999, 0.056165886, -0.065600252, 0.033496522, -0.004012621),
    5: (-3.8827e+39, -0.073173783, -0.048310214, -0.048471481, -0.007110659, 0.024158409, 0.002714519, -0.002530861),
    6: (-73967000.0, -0.032490115, 0.050352434, -0.14868942, 0.16068409, -0.095065845, 0.022768551, 0.000557078),
    7: (4.3773, -0.034664225, 0.044423806, 0.063383247, -0.054839959, -0.010786422, 0.022454412, -0.004861871),
    8: (-0.3598, 0.008732878, -0.040930683, 0.059748774, -0.03640046, 0.016734178, -0.002851292, 0.000119633),
    9: (-7.1048, 0.000329086, -0.18704355, 0.37058621, -0.43324906, 0.29995841, -0.11032396, 0.01631166),
    10: (0.15105, -0.15593672, 0.24229187, -0.25813956, 0.17175779, -0.064025755, 0.0123, -0.00096),
    11: (-10.947, -0.15593672, 0.028249781, -0.001905793, -0.000237234, 1.57e-05, 5.14e-06, -5.04e-07),
    12: (-5.3218, -0.10511044, 0.016127567, -0.002901687, 0.000313051, -1.81e-05, 4.82e-07, -7.03e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.866, 0.42, 1.7458),  # 1
    (2.513, 0.252, None),
    (3.401, 0.403, 1.514),
    (8.056, 0.282, None),
    (-1584.254, 0.266, 1.5807),  # 5
    (-1584.151, 0.161, None),
    (-3.175, 0.64, 1.53),
    (-1.478, 0.049, None),
    (-1.455, 0.259, 1.707),
    (-4.283, 0.197, None),  # 10
    (1.597, 1.002, 1.6886),
    (1.756, 0.691, None),
    (INF, 0.21, 1.5168),
    (INF, 0.668, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10656379B2/embodiment-1")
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
