"""Miniature camera lens, 6 elements, 4.8 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.64, 0.00668646, 0.00141491, -0.00663094, 0.00404931, -0.00212962, 0.0),
    2: (0.0, -0.0724173, 0.0790472, -0.0724825, 0.0339585, -0.00735998, 0.0),
    4: (-1.2, -0.0420543, 0.0637923, -0.029313, 0.0107067, -0.000158091, 0.0),
    5: (2.55, -0.0370221, 0.0157799, 0.0300567, -0.038832, 0.0169941, 0.0),
    6: (0.0, -0.05635, -0.00453111, 0.017055, -0.013823, 0.00520595, 0.0),
    7: (0.0, -0.0887993, -0.0190934, -0.000171206, 0.00770437, -0.00120274, 0.0),
    8: (0.0, -0.017032, -0.0470317, -0.00986428, 0.00975, -0.00128911, 0.0),
    9: (0.0, 0.0140209, -0.0473063, 0.00894713, 0.002465, -0.00061, 0.0),
    10: (0.0, 0.0517961, -0.144315, 0.0815019, -0.0240731, 0.00396456, -0.000282333),
    11: (0.0, 0.0132072, -0.0657207, 0.0293835, -0.00622187, 0.000678766, -3.02496e-05),
    12: (-45.2, -0.153977, 0.0446199, -0.00596722, 0.000426724, -1.51912e-05, 1.8008e-07),
    13: (-10.1, -0.0552598, 0.0127355, -0.00166877, 7.90401e-05, 1.54248e-06, -1.78769e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.783, 0.84, 1.4971),  # 1
    (10.242, 0.0, None),
    (INF, 0.11, None),
    (2.817, 0.25, 2.00178),
    (2.285, 0.66, None),  # 5
    (-57.342, 0.41, 1.54358),
    (12.072, 0.15, None),
    (5.424, 0.36, 1.54358),
    (-109.05, 0.36, None),
    (-279.68, 0.53, 1.60641),  # 10
    (253.92, 0.12, None),
    (2.693, 0.64, 1.54358),
    (1.353, 0.43, None),
    (INF, 0.21, 1.5168),
    (INF, 0.35, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9664881B2/embodiment-2")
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
