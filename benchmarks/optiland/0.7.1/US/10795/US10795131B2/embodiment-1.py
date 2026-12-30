"""Miniature camera lens, 5 elements, 3.764 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.021616, -0.0094865, 0.065316, -0.20828, 0.38728, -0.45318, 0.30489, -0.10069),
    2: (-63.284, 0.005828, -0.19769, 0.7026, -1.5121, 1.9264, -1.3249, 0.36438),
    3: (18.928, -0.034721, 0.10746, 0.01847, -0.084651, 0.063894, 0.014414, -0.022456),
    4: (38.587, -0.03393, 0.77021, -3.5924, 11.116, -19.657, 18.607, -7.3403),
    5: (57.823, -0.16947, 0.3251, -1.8875, 6.2661, -11.787, 11.775, -4.8342),
    6: (4.1063, -0.12699, -0.02166, 0.17877, -0.4257, 0.48609, -0.24066, 0.035584),
    7: (-7.5393, -0.055422, 0.069091, -0.086864, 0.069872, -0.027921, 0.0052749, -0.00037854),
    8: (-0.99982, 0.18181, -0.14754, 0.11314, -0.049372, 0.012515, -0.0017694, 0.00010782),
    9: (-14.655, -0.066916, 0.02251, -0.003102, 0.00039483, -6.7559e-05, 7.6757e-06, -3.3873e-07),
    10: (-12.475, -0.063494, 0.025645, -0.0089726, 0.0019996, -0.00027736, 2.16e-05, -6.8477e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.366, 0.644, 1.5441),  # 1
    (5.196, 0.087, None),
    (207.43, 0.224, 1.6614),
    (6.774, 0.416, None),
    (-6.738, 0.287, 2.024),  # 5
    (-8.711, 0.382, None),
    (-6.426, 0.668, 1.5441),
    (-1.068, 0.351, None),
    (-2.853, 0.326, 1.5352),
    (1.672, 0.355, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.53, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10795131B2/embodiment-1")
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
