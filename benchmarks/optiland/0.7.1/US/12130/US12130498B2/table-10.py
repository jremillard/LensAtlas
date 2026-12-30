"""Wide-angle lens, 7 elements, 1.324 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (147.0342, 9.0834e-05, -0.00024856, 1.8901e-05, -1.3436e-06, 9.4112e-09),
    4: (-0.8798, 0.015156, 0.00039523, 0.00013745, -0.00019255, 1.0019e-05),
    7: (94.4058, -0.0029865, 0.00049999, -0.0018662, -0.00015972, 0.00013146),
    8: (-100.21, 0.0034323, -0.0033855, -0.0070055, -0.0031314, 0.0035899),
    10: (2.5592, 0.0024037, -0.0069297, 0.010767, -0.014561, 0.0057377),
    11: (-0.8293, -0.065733, -0.022381, -0.03896, 0.012466, -0.0021671),
    12: (8.1224, -0.0077785, 0.00032616, 0.00069034, 8.425e-05, -3.2559e-05),
    13: (-10.9126, 0.00078084, 0.0018841, 7.0703e-05, -1.6101e-05, 4.3761e-06),
    14: (0.5766, 0.0084572, 0.0012717, 0.00062001, -0.00012475, 1.8944e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.0, 1.07, 1.8),  # 1
    (4.0, 2.75, None),
    (57.2, 0.85, 1.51),
    (1.5, 1.87, None),
    (11.7, 1.89, 1.92),  # 5
    (-6.8, 0.1, None),
    (-20.0, 0.75, 1.51),
    (11.0, 0.05, None),
    (INF, 0.1, None),
    (3.6, 2.2, 1.54),  # 10
    (-1.3, 0.55, 1.64),
    (-15.0, 0.29, None),
    (4.0, 1.71, 1.54),
    (-3.8, 1.05, None),
    (INF, 0.55, 1.52),  # 15
    (INF, 0.1, None),
    (INF, 0.4, 1.52),
    (INF, 0.867894, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12130498B2/table-10")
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
