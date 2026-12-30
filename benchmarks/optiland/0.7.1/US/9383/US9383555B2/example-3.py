"""Camera lens, 6 elements, 4.63 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.0077486443, 0.0012716555, -0.0004333643, -0.00021760088, -2.5513301e-05, -7.5523981e-06, -2.2859767e-05, 1.6889624e-05),
    7: (-1.0, 0.0026789274, -0.0010103058, -0.00057293572, 0.00019851144, -0.00014341074, -1.6766734e-06, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -0.0062026828, 0.0027236052, -0.00030511802, -0.0001717942, -3.0608921e-05, 1.8431415e-05, -2.0068488e-06, 1.4573847e-07),
    10: (-1.0, -0.0011390821, -0.0011756415, -0.00091406236, -0.0004886507, -4.9534555e-05, 0.00015848561, 0.0, 0.0),
    11: (-1.0, -0.0017517292, 0.0001399276, 0.00045056149, -0.0013115059, -0.00052267657, 0.00039550621, 0.0, 0.0),
    12: (-1.0, -0.002285883, 0.0013920545, -0.0019586408, -0.00072439547, -1.49112e-05, 0.00015513427, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-15.0107, 1.00005, 1.5891),  # 1
    (3.0422, 1.68716, None),
    (7.9319, 3.00019, 1.883),
    (-5.4959, 2e-05, None),
    (INF, 0.7, None),  # 5
    (-3.6033, 0.7, 1.6336),
    (13.3327, 0.15, None),
    (3.8015, 2.30004, 1.5339),
    (-4.3179, 0.2, None),
    (-10000.0, 1.80007, 1.5339),  # 10
    (-11.8194, 0.50036, None),
    (-9.2974, 0.70002, 1.6336),
    (INF, 2.6, None),
    (INF, 1.5, 1.5168),
    (INF, 0.35643, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9383555B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
