"""Miniature camera lens, 7 elements, 4.885 mm, f/1.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.47091, -0.0077061, -0.0046848, -0.00042824, 0.001016, -0.00071645, 0.00020546, -2.8969e-05),
    2: (-21.787, -0.028419, 0.035121, -0.019258, 0.0054693, -0.0014882, 0.0003431, -4.1213e-05),
    3: (1.6834, -0.089181, 0.066204, -0.029569, 0.011645, -0.0048397, 0.00107, -0.00024619),
    4: (4.5027, -0.007313, -0.021705, 0.066028, -0.098894, 0.075887, -0.031039, 0.0050121),
    5: (91.215, -0.073113, 0.063004, -0.16548, 0.18074, -0.11276, 0.039847, -0.0058697),
    6: (-32.304, -0.05867, 0.099946, -0.19635, 0.18289, -0.099405, 0.03173, -0.0042319),
    7: (892.58, -0.054559, 0.09796, -0.1126, 0.067101, -0.019184, 0.0021984, 1.2929e-05),
    8: (-360.91, -0.071342, 0.042353, -0.029224, 0.011542, 0.00061869, -0.0015826, 0.00031221),
    9: (-96.699, -0.0061415, -0.01392, 0.038404, -0.042114, 0.018801, -0.0039146, 0.00031233),
    10: (-36.401, -0.099511, 0.056623, 0.015214, -0.032641, 0.014357, -0.0026904, 0.00018766),
    11: (-9.6924, 0.023903, -0.10415, 0.090562, -0.041239, 0.0098095, -0.0011603, 5.4646e-05),
    12: (-727.25, 0.078744, -0.12738, 0.075803, -0.025291, 0.0047341, -0.00045794, 1.781e-05),
    13: (-11.192, -0.15053, 0.047268, -0.0050362, -0.00018229, 8.6881e-05, -7.0335e-06, 1.8766e-07),
    14: (-4.9591, -0.087908, 0.034937, -0.0083008, 0.0011662, -9.6608e-05, 4.3981e-06, -8.6399e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.587, 0.677, 1.6991),  # 1
    (3.612, 0.028, None),
    (2.686, 0.427, 1.5468),
    (4.157, 0.513, None),
    (14.246, 0.287, 1.6667),  # 5
    (8.284, 0.17, None),
    (-42.568, 0.263, 1.6555),
    (13.4, 0.177, None),
    (3.299, 0.329, 1.7217),
    (2.449, 0.131, None),  # 10
    (2.186, 0.56, 1.5462),
    (9.699, 0.065, None),
    (2.798, 0.848, 1.5363),
    (2.281, 0.535, None),
    (INF, 0.21, 1.5183),  # 15
    (INF, 0.892, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11435558B2/embodiment-2")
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
