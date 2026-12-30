"""Miniature camera lens, 6 elements, 3.99 mm, f/1.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0294, -0.007632, 0.042162, -0.12865, 0.24608, -0.31443, 0.26379, -0.14009, 0.042462, -0.005623),
    2: (-84.988, -0.080542, 0.44699, -1.2798, 2.4335, -3.1689, 2.7715, -1.5517, 0.50109, -0.070899),
    3: (-0.6861, -0.17819, 0.63982, -1.6557, 3.1674, -4.2575, 3.9138, -2.3318, 0.81089, -0.12489),
    4: (-0.3329, -0.10658, 0.16579, 0.30978, -2.5703, 7.4932, -12.146, 11.514, -5.9673, 1.3114),
    5: (-99.0, -0.071994, 0.070692, -0.42131, 1.1357, -1.8958, 1.7499, -0.71414, -0.040835, 0.08749),
    6: (99.0, -0.15281, -0.0039631, 0.29851, -0.88206, 1.2499, -1.1032, 0.63003, -0.21103, 0.030452),
    7: (-79.6274, -0.22938, 0.084816, 0.0098406, 0.11087, -0.49323, 0.58834, -0.29957, 0.064548, -0.0041625),
    8: (-49.0334, -0.16578, 0.0091442, 0.10467, -0.086646, -0.032912, 0.077218, -0.039213, 0.0083595, -0.00066061),
    9: (59.893, -0.022478, -0.050185, -0.022082, 0.12258, -0.1364, 0.074855, -0.022358, 0.0035164, -0.00023145),
    10: (-7.9801, -0.10162, 0.13472, -0.19858, 0.18208, -0.093459, 0.028323, -0.0051157, 0.00051401, -2.2277e-05),
    11: (-2.3123, -0.1292, 0.028849, 0.0022501, 0.0084625, -0.0067319, 0.0020391, -0.00031662, 2.5336e-05, -8.3322e-07),
    12: (-10.6502, -0.1073, 0.062564, -0.030571, 0.011335, -0.0030617, 0.0005703, -6.9216e-05, 4.9269e-06, -1.5482e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.7217, 0.8417, 1.55),  # 1
    (52.7404, 0.0375, None),
    (3.8732, 0.2, 1.67),
    (2.0244, 0.3923, None),
    (-667.1407, 0.4916, 1.55),  # 5
    (-52.4415, 0.1294, None),
    (10.3656, 0.3023, 1.67),
    (10.1402, 0.2808, None),
    (35.6847, 0.6477, 1.55),
    (-1.4947, 0.3374, None),  # 10
    (-3.2103, 0.3622, 1.54),
    (1.7521, 0.2054, None),
    (INF, 0.21, 1.52),
    (INF, 0.5119, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11112585B2/embodiment-3")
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
