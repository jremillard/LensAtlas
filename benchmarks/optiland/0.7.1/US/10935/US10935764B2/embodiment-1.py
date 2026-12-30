"""Miniature camera lens, 6 elements, 4.271 mm, f/2.2. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.27441, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-551.37, 0.013335, 0.0074601, -0.013986, 0.01696, -0.0046455, 0.00061043, 0.0020175),
    3: (-66.526, -0.0031846, -0.0027096, 0.020416, 0.0031508, -0.010652, 0.019887, -0.0016885),
    4: (2.7735, -0.022706, 0.0043647, 0.0078481, 0.010181, 0.0022249, -0.0081575, 0.004897),
    5: (6.1039, -0.058704, -0.0090464, 0.0055971, -0.011275, -0.0081396, 0.0069263, -0.0057316),
    6: (52.676, -0.0072872, -0.070496, 0.011892, 0.02567, -0.029318, -0.039327, 0.030422),
    7: (-107.03, -0.062679, 0.043923, 0.022089, -0.013366, 0.0033341, -0.0044474, 0.002595),
    8: (140.71, -0.11685, 0.055579, 0.00026737, -0.0017709, -0.00011777, -0.00012554, 0.00011461),
    9: (0.0, -0.10504, 0.0042523, -0.0011917, 0.0012514, -0.001195, 0.00042055, 0.00045884),
    10: (-0.47218, -0.036381, 0.0072303, -0.0048413, 0.00068216, -7.3411e-05, -1.2855e-05, 8.0828e-06),
    11: (-4.9693, 0.046222, 0.0048394, -0.0019065, 0.00025469, -7.362e-06, -9.7145e-07, 4.9424e-08),
    12: (4.1971, -0.036566, 0.0074499, 8.2715e-05, -6.6947e-05, -6.2412e-06, 1.3001e-06, -4.3445e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.936, 0.469, 1.5449),  # 1
    (10.393, 0.04, None),
    (5.119, 0.25, 1.8081),
    (3.612, 0.409, None),
    (-3.608, 0.23, 1.6613),  # 5
    (-9.985, 0.075, None),
    (5.966, 0.519, 1.5352),
    (-24.316, 0.639, None),
    (12.583, 0.596, 1.5352),
    (-1.881, 0.767, None),  # 10
    (-1.96, 0.31, 1.755),
    (7.198, 0.221, None),
    (INF, 0.21, 1.5168),
    (INF, 0.5, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10935764B2/embodiment-1")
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
