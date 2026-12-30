"""Miniature camera lens, 5 elements, 1.89 mm, f/2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.092  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (15.735, 0.5423, -1.5656, 10.296, -54.399, 191.74, -436.78, 615.53, -489.34, 166.11),
    2: (2.2949, 1.0658, -7.5265, 143.26, -1656.5, 12275.0, -57428.0, 164510.0, -262530.0, 177700.0),
    4: (-1.3046, -0.086836, 0.50146, -26.684, 394.9, -3690.8, 21661.0, -79346.0, 165340.0, -150470.0),
    5: (3.5792, -0.77575, 0.35572, 6.34, -65.83, 291.65, -732.19, 890.15, -128.36, -554.93),
    6: (-15.8435, -0.65769, -0.26411, 12.565, -98.178, 426.28, -1142.5, 1861.2, -1672.8, 633.9),
    7: (1.8885, -0.40689, -0.63691, 7.7122, -33.814, 89.315, -150.43, 157.77, -93.431, 23.802),
    8: (52.6087, 0.16982, -0.5948, 1.1358, 1.6276, -11.398, 23.692, -25.872, 14.95, -3.611),
    9: (-1.0569, 0.087148, 0.065591, -0.37162, 0.20652, 1.0729, -2.532, 2.5848, -1.2818, 0.24294),
    10: (-2.2561, -0.71324, 0.73165, -0.9487, 1.0534, -0.84028, 0.42419, -0.11762, 0.015777, -0.0010236),
    11: (-3.2905, -0.38461, 0.45771, -0.43498, 0.31049, -0.15774, 0.054341, -0.011964, 0.0015103, -8.2679e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.2645, 0.23, 1.55),  # 1
    (1.338, 0.3123, None),
    (INF, 0.0674, None),
    (6.244, 0.5176, 1.55),
    (-2.032, 0.1517, None),  # 5
    (2.0875, 0.2556, 1.67),
    (2.3534, 0.1858, None),
    (-7.1761, 0.8975, 1.54),
    (-0.8207, 0.03, None),
    (1.4187, 0.4493, 1.62),  # 10
    (0.61, 0.4931, None),
    (INF, 0.21, 1.52),
    (INF, 0.4375, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11662558B2/example-5")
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
