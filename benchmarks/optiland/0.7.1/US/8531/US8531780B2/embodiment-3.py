"""Miniature camera lens, 4 elements, 4.24 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.94528, 0.0212366, -0.00275958, 0.000188082, -5.7692e-06, 1.83495e-08, 0.0, 0.0),
    2: (-1.04185, 0.029818, 0.00183102, -0.00225581, 0.00093941, -0.000128065, 1.02269e-05, 0.0),
    6: (-1.0, -0.160581, 0.1051, -0.0551268, 0.0196093, -0.00997343, 0.00466106, -0.000938111),
    7: (-13.2234, -0.053605, 0.0426331, -0.00516468, -0.00515517, 0.00202829, -3.64831e-05, -7.14047e-05),
    8: (-1.0, 0.00686188, -0.0177352, 0.0194171, -0.00537792, -0.000686504, 0.000654031, -0.000101965),
    9: (-0.119102, 0.0125931, 0.00117631, -0.00316974, 0.00454995, -0.00205658, 0.000474514, -4.98153e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.30817, 1.437, 1.53),  # 1
    (1.13877, 4.3, None),
    (INF, 0.07, None),
    (2.2728, 1.257, 1.517),
    (-4.9363, 0.511, None),  # 5
    (12.225, 0.3, 1.632),
    (2.48465, 0.55, None),
    (21.7659, 0.676, 1.53),
    (-4.3267, 2.0, None),
    (INF, 0.3, 1.517),  # 10
    (INF, 0.5, None),
    (INF, 0.4, 1.517),
    (INF, 0.806, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8531780B2/embodiment-3")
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
