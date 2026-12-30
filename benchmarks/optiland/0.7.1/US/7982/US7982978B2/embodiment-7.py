"""Miniature camera lens, 4 elements, 5.55 mm, f/2.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (3.1456, -0.011554, 0.027909, -0.081322, 0.02796, 0.035069, -0.01876, -0.04104, 0.025394),
    3: (15.37508, 0.038243, -0.068852, 0.0125, 0.013566, -0.0060729, -0.015126, -0.0068507, 0.009549),
    4: (-0.33783, 0.067024, -0.037942, -0.003104, 0.008381, -0.00022691, -0.0119, -0.0033813, 0.017174),
    5: (-0.56503, 0.027997, -0.042903, -0.018395, 0.013989, 0.010886, 0.0034923, 0.00051587, -0.0015298),
    6: (-5.82771, 0.054742, -0.15264, 0.039188, 0.018601, -0.00064017, -0.0030013, -0.00090033, 0.00046109),
    7: (-1.00965, 0.010458, -0.065312, 0.0029784, 0.0060879, 0.0011105, -0.00049924, -0.00022353, 5.4487e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.6549, 1.597, 1.525),  # 1
    (-2.02053, 0.81, 1.586),
    (-6.12879, 0.624, None),
    (-1.18289, 0.728, 1.586),
    (-1.82113, 0.243, None),  # 5
    (2.9694, 1.537, 1.525),
    (2.36034, 0.49, None),
    (INF, 0.16, 1.517),
    (INF, 1.001, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7982978B2/embodiment-7")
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
