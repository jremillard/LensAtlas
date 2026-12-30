"""Miniature camera lens, 6 elements, 4.92889 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.028, -0.008, -0.042, 0.036, -0.027),
    3: (23.23, -0.034, -0.019, -0.031, 0.023, -0.009),
    4: (47.597, -0.017, -0.004, -0.027, 0.025, -0.003),
    5: (-1.309, -0.021, 0.007, -0.016, 0.019, -0.006),
    6: (0.0, 0.029, -0.017, 0.012, 0.007, -0.003),
    7: (0.0, 0.033, -0.021, 0.011, -0.002, 0.001),
    8: (-3.936, -0.084, 0.06, -0.02, 0.009, -0.002),
    9: (0.542, -0.026, 0.043, -0.016, 0.007, -0.001),
    10: (-3.671, -0.004, -0.001, 0.0, 0.0, 0.0),
    11: (-6.912, -0.003, 0.0, 0.0, 0.0, 0.0),
    12: (-6.461, -0.072, 0.026, -0.006, 0.001, 0.0),
    13: (-4.343, -0.049, 0.014, -0.003, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.03, None),  # 1
    (2.9554, 0.646, 1.547),
    (-6.6437, 0.131, None),
    (-9.0714, 0.45, 1.547),
    (-2.5254, 0.1, None),  # 5
    (-2.5086, 0.47, 1.62),
    (-21.3799, 0.589, None),
    (-1.652, 0.792, 1.547),
    (-1.9559, 0.1, None),
    (4.523, 0.545, 1.547),  # 10
    (4.1263, 0.314, None),
    (2.2566, 0.927, 1.547),
    (1.6405, 0.355, None),
    (INF, 0.3, 1.519),
    (INF, 0.75, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9389394B2/table-1")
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
