"""Miniature camera lens, 6 elements, 4.711 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2228, 0.0054457, 0.0079018, -0.025397, 0.00094528, 0.0034899, 0.016927, -0.018501),
    2: (195.5, -0.10277, 0.11946, -0.034944, -0.050059, 0.0019003, 0.015806, -0.005006),
    3: (110.48, -0.14521, 0.22031, -0.060243, -0.048491, -0.0068946, 0.015236, 0.0045801),
    4: (4.7988, -0.067945, 0.11603, -0.025695, 6.2754e-05, -0.040484, 0.045503, -0.01657),
    5: (0.0, -0.12894, -0.028498, 0.0076384, -0.0069128, 0.051556, -0.0011059, -0.014933),
    6: (-341.14, -0.089894, -0.041542, 0.01481, 0.029427, -0.0031074, 0.0049124, -0.0035854),
    7: (-86.909, -0.097454, 0.072418, -0.016823, -0.0021549, 0.0021069, -0.00125, 2.5166e-05),
    8: (-26.24, -0.11431, 0.060856, -0.0026837, -0.0025444, -0.00034279, 0.0001357, 6.9818e-06),
    9: (-2.5695, -0.077745, 0.0029859, 0.00046076, -0.0010019, 0.00058278, -0.00018742, 2.4274e-05),
    10: (0.0, 0.021544, -0.029438, 0.0087915, -0.0015407, 0.00017936, -1.5105e-05, 3.2294e-07),
    11: (-1.8552, 0.021532, -0.015728, 0.0058116, -0.00099056, 8.9649e-05, -4.2295e-06, 8.394e-08),
    12: (-11.817, 0.0063914, -0.0081874, 0.0026454, -0.00051322, 5.257e-05, -2.6641e-06, 6.0135e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.716, 0.635, 1.5439),  # 1
    (39.446, 0.053, None),
    (17.168, 0.199, 1.6448),
    (3.799, 0.593, None),
    (10.577, 0.162, 1.741),  # 5
    (15.193, 0.284, None),
    (-5.699, 0.41, 1.6355),
    (-12.975, 0.39, None),
    (3.319, 0.699, 1.5352),
    (-9.833, 0.727, None),  # 10
    (-1.278, 0.25, 1.5352),
    (-6.484, 0.35, None),
    (INF, 0.21, 1.5168),
    (INF, 0.24, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10281685B1/embodiment-3")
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
