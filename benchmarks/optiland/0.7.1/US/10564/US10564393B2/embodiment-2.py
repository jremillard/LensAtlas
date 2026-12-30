"""Infrared lens, 4 elements, 2.51 mm, f/1.96. Optiland 0.7.1.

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
    2: (-1.7067, 0.031501, 0.10523, -0.49762, 1.2243, -1.6974, 0.82512),
    3: (-34.722, 0.075638, -0.33841, 1.0715, -2.4651, 1.0106, 1.6373),
    5: (319.53, -0.22843, -0.18532, -0.12821, -0.28022, -0.027457, -1.5936),
    6: (20.415, -0.14221, -0.054287, -0.35515, 0.80429, -0.91044, 0.38687),
    7: (0.64636, 0.10126, -0.1832, -0.094963, 0.60474, -0.46538, 0.11184),
    8: (-1.1237, 0.18602, -0.29504, 0.15469, -0.0071032, -0.00073579, -0.0024339),
    9: (-7.7196, 0.028056, -0.22412, 0.21715, -0.10318, 0.024084, -0.0022056),
    10: (-3.5453, -0.091849, 0.012143, 0.01031, -0.0064022, 0.001333, -9.8358e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (1.748, 0.395, 1.6127),
    (3.853, 0.075, None),
    (INF, 0.425, None),
    (-13.624, 0.414, 1.6127),  # 5
    (-7.044, 0.244, None),
    (-1.683, 0.79, 1.6127),
    (-0.829, 0.032, None),
    (1.27, 0.402, 1.6127),
    (0.668, 0.671, None),  # 10
    (INF, 0.3, 1.517),
    (INF, 0.4, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564393B2/embodiment-2")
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
