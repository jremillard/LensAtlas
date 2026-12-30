"""Wide-angle lens, 7 elements, 1.216 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.061  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-3.74811, -0.00853323, 0.000655234, -1.82103e-05, 2.10044e-07, 0.0, 0.0),
    4: (-1.42582, 0.00624694, 0.0118284, -0.00810744, 0.0023376, -0.000345134, 2.308e-05),
    5: (-1.61597, -0.0195256, -0.00084153, 0.0013281, -5.04871e-05, -1.34352e-05, 3.55871e-23),
    6: (-2.37539, -0.0128292, 0.00236218, -4.38786e-05, 1.48007e-05, 2.89897e-06, 3.5488e-23),
    10: (172518.0, 0.00916918, -0.018693, 0.00585384, -0.000705353, -1.53803e-05, 3.53833e-23),
    11: (-0.569689, 0.123804, -0.08141, 0.0227141, -0.00265199, 5.60579e-05, 3.68688e-23),
    12: (-0.569689, 0.123804, -0.08141, 0.0227141, -0.00265199, 5.60579e-05, 3.68688e-23),
    13: (-18.7833, -0.0304586, 0.00726711, -0.00102491, 6.84402e-05, 5.1776e-20, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.4257, 0.7931, 1.7725),  # 1
    (4.998, 2.0496, None),
    (2.7767, 0.6654, 1.53345),
    (1.0417, 2.7583, None),
    (-3.0608, 1.4, 1.65521),  # 5
    (-3.0125, 1.0721, None),
    (INF, 0.1218, None),
    (4.2813, 2.2077, 1.618),
    (-3.8676, 0.2527, None),
    (846.4704, 0.7, 1.65521),  # 10
    (1.8962, 0.005, 1.56732),
    (1.8962, 2.7119, 1.53345),
    (-3.4527, 1.3518, None),
    (INF, 0.7, 1.5168),
    (INF, 0.125, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11467374B2/example-4")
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
