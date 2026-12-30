"""Infrared lens, 4 elements, 2.54 mm, f/1.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-11.246, 0.059853, -0.023996, -0.58338, 1.8193, -2.7655, 1.5352),
    3: (110.99, -0.086413, -0.099129, 0.07325, -0.084609, -0.5375, 0.93605),
    5: (6.1845, -0.26998, -0.18062, 0.015446, 0.31075, -1.4404, 1.2956),
    6: (24.935, -0.10465, -0.21756, 0.34141, -0.52346, 0.27999, -0.037109),
    7: (-3.5504, 0.31257, -0.86546, 1.5932, -1.795, 1.0428, -0.24336),
    8: (-3.197, -0.15837, 0.10246, -0.17069, 0.28826, -0.17547, 0.035853),
    9: (-1.3252, -0.33444, 0.18073, -0.06211, 0.012504, -0.001353, 6.2583e-05),
    10: (-3.3444, -0.11831, 0.050238, -0.013888, 0.0018671, -9.4703e-05, -1.9488e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (2.339, 0.429, 1.6127),
    (20.778, 0.0, None),
    (INF, 0.525, None),
    (-16.328, 0.354, 1.6127),  # 5
    (13.611, 0.252, None),
    (-1.969, 0.626, 1.6127),
    (-0.91, 0.022, None),
    (1.118, 0.438, 1.6127),
    (0.683, 0.694, None),  # 10
    (INF, 0.3, 1.517),
    (INF, 0.4, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564393B2/embodiment-5")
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
