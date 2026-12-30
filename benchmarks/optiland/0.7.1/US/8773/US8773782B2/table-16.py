"""Miniature camera lens, 6 elements, 4.36 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-7.37794, 0.202964, -0.182197, 0.140829, -0.0295269, -0.0575372, 0.0210345),
    5: (32.4959, -0.0215843, 0.0547852, -0.201289, 0.284783, -0.267407, 0.0769446),
    6: (-90.0, -0.0181672, 0.0188546, 0.23133, -0.65778, 0.683637, -0.284876),
    7: (3.58896, -0.0337616, 0.043022, 0.137918, -0.347932, 0.336467, -0.1167),
    8: (-90.0, -0.166744, -0.166738, 0.242464, -0.215533, 0.0934803, 0.0),
    9: (-90.0, -0.1053, -0.101983, 0.116308, -0.0483787, 0.016093, 0.0),
    10: (3.00717, 0.00243484, 0.0828282, -0.173314, 0.196304, -0.0958341, 0.0178418),
    11: (-3.40417, -0.116275, 0.113406, -0.0872395, 0.0433763, -0.00972933, 0.000655676),
    12: (-88.821, -0.019091, -0.020324, 0.00846071, -0.000569618, -0.000118095, 1.41063e-05),
    13: (-10.3637, -0.0533233, 0.011797, -0.00390282, 0.000949146, -0.000132178, 8.07987e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2, 1.527),  # 1
    (INF, 0.3, None),
    (INF, -0.23, None),
    (1.64207, 0.775, 1.544),
    (-13.7468, 0.068, None),  # 5
    (100.0, 0.262, 1.634),
    (2.86809, 0.484, None),
    (-14.912, 0.306, 1.634),
    (-27.094, 0.278, None),
    (-2.74693, 0.945, 1.544),  # 10
    (-0.86777, 0.277, None),
    (-4.6121, 0.365, 1.544),
    (1.39485, 1.391, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8773782B2/table-16")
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
