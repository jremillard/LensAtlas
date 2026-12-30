"""Miniature camera lens, 3 elements, 2.85 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.080031, 0.010641, -0.15747, 0.37791, -0.64855, -1.4141, 0.0),
    2: (0.0, -0.083465, 0.069562, -1.1884, -0.62387, 3.3805, 0.0),
    4: (0.72447, -0.097511, 0.12697, 1.8885, -5.7166, -2.1631, 7.2831),
    5: (-3.6823, -0.26228, 0.59457, -0.20606, 0.19165, -0.29121, 0.23209),
    6: (-7.8188, -0.31187, 0.21103, -0.0591, 0.00027403, -0.0021912, 0.0017612),
    7: (-5.1165, -0.22174, 0.1252, -0.055857, 0.011596, -0.00027258, -0.00039578),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.09, 0.427, 1.544),  # 1
    (8.361, 0.042, None),
    (INF, 0.413, None),
    (-1.143, 0.566, 1.634),
    (-1.638, 0.431, None),  # 5
    (1.33, 0.464, 1.544),
    (1.057, 0.5, None),
    (INF, 0.3, 1.517),
    (INF, 0.267, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8537474B1/example-1")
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
