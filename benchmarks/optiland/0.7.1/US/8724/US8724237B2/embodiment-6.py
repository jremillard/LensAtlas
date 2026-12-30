"""Miniature camera lens, 6 elements, 3.98 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-6.2098, -0.018519, -0.02023, 0.010184, -0.024708, 0.020378, -0.0040529, 0.0),
    2: (-6.9313, -0.15441, 0.0058544, 0.047464, -0.0054939, -0.017126, 0.0093836, 0.0),
    4: (-4.5659, -0.11973, -0.050307, 0.12162, -0.03167, -0.017285, 0.00079347, 0.0),
    5: (-28.348, -0.010829, -0.23831, 0.39308, -0.36054, 0.16303, -0.031232, 0.0),
    6: (-30.0, -0.025309, -0.088284, 0.11346, -0.11656, 0.042188, 0.00072134, 0.0),
    7: (-9.4122, -0.075662, 0.1382, -0.22694, 0.18063, -0.075874, 0.013138, 0.0),
    8: (-2.2393, -0.13763, 0.03336, 0.015188, -0.031864, 0.025824, -0.0070537, 0.0),
    9: (1.0835, -0.12107, 0.0029806, 0.025552, -0.028488, 0.018235, -0.0039071, 6.5294e-05),
    10: (-23.11, 0.015502, -0.0177, -0.020206, 0.04422, -0.024889, 0.0057094, -0.00050522),
    11: (-3.892, -0.0537, 0.024501, -0.027409, 0.039834, -0.01804, 0.0031522, -0.00018606),
    12: (-1.0, -0.016554, -0.13071, 0.13288, -0.067007, 0.017186, -0.0017247, 1.5615e-06),
    13: (-6.338, -0.062247, 0.019006, -0.0041922, 0.00039258, 1.6708e-05, -6.8188e-06, 4.2075e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.74, 0.407, 1.544),  # 1
    (4.091, 0.069, None),
    (INF, 0.095, None),
    (3.475, 0.567, 1.544),
    (-3.968, 0.034, None),  # 5
    (121.547, 0.25, 1.634),
    (2.728, 0.422, None),
    (3.521, 0.28, 1.634),
    (3.844, 0.279, None),
    (-4.692, 0.713, 1.544),  # 10
    (-0.916, 0.05, None),
    (-100.0, 0.679, 1.544),
    (1.021, 0.7, None),
    (INF, 0.2, 1.517),
    (INF, 0.606, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8724237B2/embodiment-6")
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
