"""Miniature camera lens, 5 elements, 5.7 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.26, -0.006011, 0.004555, -0.0114, 0.005896, -0.00766, 0.005633, -0.003706),
    2: (0.0, 0.03346, -0.02148, -0.01342, -0.01061, 0.003525, 0.0, 0.0),
    3: (1.248, 0.1407, -0.1057, 0.04976, -0.0179, -0.01431, 0.01182, 0.0),
    4: (0.0, 0.1, -0.04704, 0.01326, 0.01542, -0.01468, 0.005766, 0.0),
    5: (-20.645, -0.05387, -0.00634, -0.001971, 0.002628, 0.0, 0.0, 0.0),
    6: (1.356, -0.04023, 0.0002476, 0.001005, 0.000617, 0.0, 0.0, 0.0),
    7: (-0.508, 0.05679, -0.04556, 0.02594, -0.007443, 0.0008944, 0.0, 0.0),
    8: (-0.656, 0.03073, -0.005791, -0.000859, 0.001367, -0.0001517, 0.0, 0.0),
    9: (-29.637, -0.06996, 0.0153, -0.001966, 5.619e-05, 2.207e-05, -1.613e-06, -4.417e-08),
    10: (-5.617, -0.04594, 0.01064, -0.002039, 0.0002506, -2.003e-05, 9.526e-07, -2.202e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.974, 0.72, 1.5311),  # 1
    (-14.375, 0.15, None),
    (-4.1, 0.35, 1.6142),
    (55.8, 0.36, None),
    (5.6, 0.34, 1.5311),  # 5
    (3.868, 0.75, None),
    (-3.01, 0.82, 1.5311),
    (-1.634, 0.27, None),
    (4.156, 0.88, 1.5311),
    (1.582, 0.83, None),  # 10
    (INF, 0.3, 1.5168),
    (INF, 0.77, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8422145B2/table-5")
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
