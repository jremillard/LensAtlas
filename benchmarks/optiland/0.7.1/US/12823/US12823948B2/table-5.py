"""Telephoto lens, 8 elements, 20 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-3.68, 0.0014, -4.91e-05, 1.18e-05, -9.19e-07, -5.67e-08, 1.89e-08, -1.65e-09, 6.53e-11, -1e-12),
    3: (9.16, 0.000765, -0.000157, 5.72e-05, -1.25e-05, 1.72e-06, -1.49e-07, 7.87e-09, -2.33e-10, 2.96e-12),
    7: (0.989, -0.000112, -0.000165, -0.0002, 0.000188, -8.94e-05, 2.33e-05, -3.43e-06, 2.66e-07, -8.35e-09),
    8: (0.0371, 0.00793, -0.00289, 0.00109, -0.000444, 0.000131, -2.37e-05, 2.36e-06, -1.03e-07, 6.65e-10),
    9: (1.02, -9.03e-05, 3.86e-05, 5.01e-06, 3.62e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.03, -0.00966, 0.00421, -0.00135, 0.000606, -0.00024, 6.67e-05, -9.82e-06, 5.97e-07, -6.5e-09),
    11: (83.1, -0.000335, -5.11e-05, 3.59e-05, 2.72e-05, 5.61e-06, 0.0, 0.0, 0.0, 0.0),
    12: (80.0, 0.00161, 0.000671, 5.78e-05, -2.24e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (5.07, -0.000925, 0.00212, -0.000161, -5.88e-05, 1.24e-05, -1.03e-06, 4.37e-08, -9.48e-10, 8.33e-12),
    14: (-1.43, 0.00347, 4.98e-05, -0.000308, 5.25e-05, -1.15e-05, 2.87e-06, -3.51e-07, 1.93e-08, -3.91e-10),
    15: (0.0, -0.00357, -0.0012, -0.000246, 3.31e-05, 3.64e-06, 0.0, 0.0, 0.0, 0.0),
    16: (52.8, -0.00874, -0.000254, 5.39e-05, 2.92e-06, 6.38e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (9.284, 1.25, 1.535),
    (14.058, 1.16, None),
    (INF, 3.1, 1.717),
    (INF, 3.1, 1.717),  # 5
    (INF, 2.767, None),
    (4.347, 1.663, 1.535),
    (-9.646, 0.224, None),
    (-8.216, 1.11, 1.614),
    (3.67, 0.533, None),  # 10
    (20.533, 0.369, 1.544),
    (18.483, 0.338, None),
    (30.09, 1.48, 1.66),
    (-4.249, 0.36, None),
    (-6.105, 0.505, 1.639),  # 15
    (48.055, 5.392, None),
    (INF, 0.21, 1.518),
    (INF, 3.58, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12823948B2/table-5")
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
