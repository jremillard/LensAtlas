"""Dot projector lens, 4 lenses, 4.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.1283, 0.48361, -0.32341, 0.2607, -0.31058, -0.09535, 0.0, 0.0),
    2: (0.0, 0.4598, 4.4671, -41.977, 256.2, -1018.2, 2056.4, -1590.3),
    3: (0.0, -0.1967, 10.073, -657.09, 14866.0, -194360.0, 1302800.0, -3493500.0),
    4: (-21.8715, 2.4263, -4.4909, -137.88, 3015.2, -30798.0, 157200.0, -318350.0),
    5: (-60.0, -0.5671, 4.6274, -30.735, 176.18, -613.53, 1117.4, -817.9),
    6: (4.6484, 0.18892, -1.0114, 10.131, -51.681, 150.16, -224.35, 138.25),
    7: (2.395, 0.12243, -1.3146, 9.3104, -40.508, 93.836, -109.27, 50.13),
    8: (-0.3236, -0.00508, -0.10316, 0.2029, 0.14868, -2.2665, 3.962, -2.2084),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.8792, 0.5557, 1.6337),  # 1
    (3.5445, 0.6674, None),
    (-0.7276, 0.28, 1.6337),
    (1.2129, 0.4664, None),
    (-2.3466, 0.3157, 1.526),  # 5
    (-1.7694, 0.05, None),
    (-2.4112, 0.4948, 1.76),
    (-1.0141, -0.3642, None),
    (INF, 0.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10969565B2/example-7")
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
