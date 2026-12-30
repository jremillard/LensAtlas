"""Miniature camera lens, 6 elements, 3.35 mm, f/1.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2109, -0.031379, -0.011185, -0.0048276, -0.001666, -0.00056023, -0.00011319, -3.0118e-05, 9.3646e-06, -8.385e-06),
    2: (-29.8828, -0.032082, -0.004947, -0.00081782, -0.00011209, -7.419e-06, -1.3854e-05, -1.6076e-05, -1.3315e-05, -4.0271e-06),
    3: (99.0, 0.022595, 0.011642, 0.0010023, 0.00059898, 7.1322e-05, 8.9613e-06, -2.4088e-05, -1.1215e-05, -1.1297e-05),
    4: (21.8611, 0.037134, 0.0088056, 0.001192, 0.00049617, 0.00014464, 4.2123e-05, 1.5087e-05, 2.3047e-06, 9.0872e-07),
    5: (99.0, -0.088107, -0.0045229, 0.00049587, 0.00057372, 0.00012047, 3.5772e-05, -1.3459e-05, 5.4234e-07, -3.9992e-08),
    6: (99.0, -0.13285, 0.0044453, 0.0046432, 0.0018441, 9.7504e-05, -1.4702e-05, -3.4414e-05, -1.4605e-05, 3.0657e-07),
    7: (99.0, -0.26456, 0.064022, -0.010803, -0.0026113, -0.0012661, 0.00084093, -0.00023775, -0.0003009, -6.6381e-05),
    8: (5.073, -0.35876, 0.10671, -0.0374, 0.00045479, 0.00024858, 0.00059527, -0.00087208, -0.00010281, 6.2694e-05),
    9: (-11.8006, -0.70037, 0.048421, 0.049749, -0.0027996, -0.011076, -0.0036271, -0.0010799, -0.00030966, 0.00014857),
    10: (0.0, -0.070402, -0.084221, 0.025029, 0.0048929, 0.0045097, 0.0047099, 0.00032015, -0.00086271, -0.00019294),
    11: (-1.9952, -0.25367, 0.33379, -0.16711, 0.085304, -0.037072, 0.012437, -0.0038405, 0.0012646, -0.00028141),
    12: (-15.8462, -1.2389, 0.25206, -0.044859, 0.048749, -0.018295, 0.0050633, -0.0027968, 0.0011763, -0.00045656),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.1751, 0.5651, 1.55),  # 1
    (4.2391, 0.0985, None),
    (-23.1258, 0.2, 1.68),
    (7.1999, 0.2217, None),
    (34.682, 0.2726, 1.62),  # 5
    (-57.4362, 0.1818, None),
    (20.9064, 0.2033, 1.68),
    (6.7939, 0.3157, None),
    (2.856, 0.4225, 1.54),
    (-4.4039, 0.3462, None),  # 10
    (-4.6102, 0.33, 1.54),
    (1.7193, 0.1071, None),
    (INF, 0.11, 1.52),
    (INF, 0.479, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12379574B2/table-1")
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
