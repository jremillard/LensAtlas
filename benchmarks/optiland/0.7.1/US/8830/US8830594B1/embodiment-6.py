"""Miniature camera lens, 6 elements, 3.25 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (1.0448, -0.014762, -0.071968, 0.41607, -1.2418, 1.6585, -0.96108, 0.0),
    3: (6.3222, -0.14757, 0.0323, -0.027396, -0.24487, 0.25624, -0.27911, 0.0),
    4: (-0.32528, -0.19979, -0.42647, 1.5508, -3.6755, 4.1782, -2.1325, 0.0),
    5: (-2.5993, -0.059899, -0.23586, 0.427, -0.50443, 0.30869, -0.12006, 0.0),
    6: (-50.0, -0.048601, 0.13391, -0.52906, 0.74068, -0.56201, 0.1772, 0.0),
    7: (-2.5143, -0.13214, 0.057407, 0.059123, -0.18868, 0.10685, 0.00091544, 0.0),
    8: (-1.4977, 0.13567, -0.2019, 0.4313, -0.44782, 0.26414, -0.068539, 0.0),
    9: (-1.0105, -0.064033, 0.13916, -0.11851, 0.11078, -0.050069, 0.0077839, 0.0),
    10: (-11.337, 0.073038, -0.10568, 0.016839, 0.024936, -0.019072, 0.0055879, -0.00059566),
    11: (-37.892, 0.23079, -0.29954, 0.16039, -0.051017, 0.0096524, -0.00091929, 2.7992e-05),
    12: (-6.2123, -0.13905, -0.017286, 0.038635, -0.01311, 0.0020604, -0.0001588, 4.8041e-06),
    13: (-3.759, -0.13469, 0.048982, -0.0067292, -0.0007422, 0.00036564, -4.4271e-05, 1.8506e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.164, None),  # 1
    (1.797, 0.389, 1.544),
    (3.546, 0.159, None),
    (1.947, 0.24, 1.64),
    (1.906, 0.24, None),  # 5
    (-100.0, 0.725, 1.544),
    (-1.603, 0.145, None),
    (-0.747, 0.439, 1.64),
    (-1.519, 0.025, None),
    (1.932, 0.522, 1.544),  # 10
    (13.541, 0.102, None),
    (1.533, 0.491, 1.544),
    (1.026, 0.6, None),
    (INF, 0.175, 1.517),
    (INF, 0.508, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8830594B1/embodiment-6")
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
