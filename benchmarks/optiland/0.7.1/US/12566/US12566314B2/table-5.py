"""Miniature camera lens, 5 elements, 4.221 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-146.17, 0.074573, -0.28855, 0.73578, -1.6599, 2.7142, -2.9637, 2.0259, -0.78282, 0.12614),
    4: (-246.75, -0.026948, -0.11529, 0.4103, -1.0996, 1.8509, -1.9342, 1.2147, -0.42032, 0.05892),
    5: (-13.647, -0.55776, 0.98063, -1.4217, 1.5859, -1.1972, 0.5765, -0.16527, 0.024115, -0.0013543),
    6: (55.768, -0.29621, 0.44592, -0.49065, 0.42854, -0.25605, 0.098144, -0.022999, 0.0029733, -0.00015947),
    9: (-6.1285, 0.0051312, -0.041717, 0.024938, -0.0084732, 0.001872, -0.00026923, 2.4251e-05, -1.2506e-06, 2.8092e-08),
    10: (-1.4019, -0.071721, 0.011375, -9.0791e-05, -0.00041558, 0.00010868, -1.3844e-05, 9.7543e-07, -3.7236e-08, 4.9189e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.763, 1.048, 2.1984),  # 1
    (15.39, 0.618, None),
    (5.673, 0.299, 1.6613),
    (10.772, 1.005, None),
    (-1.795, 0.26, 1.6613),  # 5
    (-17.097, 0.097, None),
    (17.21, 1.528, 2.1967),
    (-4.65, 0.045, None),
    (1.756, 1.033, 1.537),
    (1.718, 0.622, None),  # 10
    (INF, 0.4, 1.5233),
    (INF, 0.42, None),
    (INF, 0.4, 1.5168),
    (INF, 0.257762, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12566314B2/table-5")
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
