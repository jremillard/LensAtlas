"""Miniature camera lens, 6 elements, 3.814 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.573, -0.026603791, -0.015177845, -0.019262383, 0.024872197, 0.000490472, -0.005331797, -0.00800219),
    2: (2.8828, -0.029135916, -0.068166279, 0.042780064, 0.014340174, -0.026312789, -0.033455228, 0.006203259),
    3: (6.9571, 0.008456535, -0.048557829, -0.046464882, 0.017250647, -0.00888495, 0.01310145, -0.056122468),
    4: (-2410.5, -0.071905404, 0.020441794, -0.12985935, 0.06069989, 0.00932546, -0.013405948, 0.000568216),
    5: (-6.9338, -0.14901702, 0.030529267, -0.025745915, -0.032389798, 0.084129212, -0.033152474, 0.000998421),
    6: (-8.1156, -0.012076854, 0.037268184, -0.1366668, 0.20128013, -0.12331558, 0.033870086, -0.003943206),
    7: (-35.559, 0.006514497, -0.015746779, 0.066265912, -0.05623015, -0.002858678, 0.025078058, -0.008951769),
    8: (757.04, -0.0189187, -0.079854976, 0.12593286, -0.096887303, 0.042753024, -0.006492507, -0.000269883),
    9: (-75.663, 0.1421004, -0.29626737, 0.39313706, -0.43820909, 0.3050212, -0.11623261, 0.017830976),
    10: (-5.4972, -0.094116188, 0.21125387, -0.26273688, 0.17430355, -0.065254459, 0.0127, -0.000979),
    11: (-12.313, -0.094116188, 0.030865165, -0.003193125, 4.89168e-05, 4.18e-05, 1.51e-06, -9.93e-07),
    12: (-6.1649, -0.13774493, 0.015931119, -0.002682215, 0.000183541, 2.79e-06, -6.43e-07, -2.57e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.546, 0.22, 1.52),  # 1
    (3.028, 0.048, None),
    (3.087, 0.616, 1.634),
    (23.817, 0.044, None),
    (4.075, 0.425, 1.709),  # 5
    (2.542, 0.186, None),
    (5.662, 0.504, 1.545),
    (-38.476, 0.463, None),
    (-3.926, 0.456, 1.656),
    (-6.494, 0.092, None),  # 10
    (1.62, 0.972, 1.733),
    (1.292, 0.475, None),
    (INF, 0.21, 1.517),
    (INF, 0.468, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10914917B2/embodiment-1")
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
