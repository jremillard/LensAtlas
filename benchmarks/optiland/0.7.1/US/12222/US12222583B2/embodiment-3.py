"""Miniature camera lens, 7 elements, 2.462 mm, f/2.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 4
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-15.373, -0.0093638, 0.00057432, -0.00041768, 0.00029956, -0.00014402, 4.1442e-05, -7.0701e-06, 6.5981e-07, -2.5554e-08),
    4: (-5.2277, -0.0056276, 4.9366e-06, 0.0002197, -0.00014555, 5.1585e-05, -1.1148e-05, 1.4988e-06, -1.1712e-07, 4.2707e-09),
    5: (2.0281, 0.016984, -0.0039833, 0.0028943, -0.015484, 0.023169, -0.015112, 0.003225, 0.0, 0.0),
    6: (-4.1453, 0.01994, 0.025278, -0.084754, 0.10821, -0.069483, 0.020084, -0.0021389, 0.0, 0.0),
    7: (4.7575, -0.054567, 0.075315, -0.13488, 0.16947, -0.12226, 0.044483, -0.0057015, -0.00075565, 0.00020379),
    8: (-1.1638, -0.048497, 0.070197, -0.062138, 0.060018, -0.038149, 0.017037, -0.0051603, 0.00089319, -6.4224e-05),
    9: (46.541, 0.0015448, 0.032623, -0.023949, 0.010415, -0.0054986, 0.0028945, -0.00097362, 0.00016775, -1.1288e-05),
    10: (90.0, -0.024674, 0.047672, -0.012062, -0.0080909, 0.0068868, -0.0023212, 0.0004188, -3.9477e-05, 1.5216e-06),
    11: (-88.785, -0.044066, 0.025763, -0.0052347, -0.00085405, 0.00076265, -0.00019792, 2.6599e-05, -1.8558e-06, 5.2884e-08),
    12: (-3.3219, -0.03031, 0.0086252, -0.002505, 0.0014266, -0.00042094, 6.1143e-05, -4.6789e-06, 1.8167e-07, -2.8216e-09),
    13: (90.0, -0.13352, 0.051307, -0.013628, 0.002879, -0.00041594, 3.6585e-05, -1.8351e-06, 4.7183e-08, -4.6176e-10),
    14: (-19.184, -0.070559, 0.027538, -0.0077084, 0.0015448, -0.00021474, 1.9963e-05, -1.1712e-06, 3.8701e-08, -5.4337e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.759, 0.8, 1.918),  # 1
    (2.763, 2.702, None),
    (-8.849, 1.62, 1.88),
    (-4.109, 1.417, None),
    (2.777, 0.583, 1.5357),  # 5
    (-4.026, 0.05, None),
    (7.325, 0.36, 1.661),
    (2.654, 0.843, None),
    (-11.024, 0.35, 1.661),
    (-25.19, 0.212, None),  # 10
    (12.097, 1.076, 1.5444),
    (-4.744, 0.5, None),
    (-285.833, 0.46, 1.661),
    (3.428, 0.2, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.729, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12222583B2/embodiment-3")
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
