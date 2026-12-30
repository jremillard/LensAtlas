"""Miniature camera lens, 6 elements, 4.54 mm, f/1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-9.7761, 0.21766, -0.25534, 0.4049, -0.57858, 0.6523, -0.51836, 0.26546, -0.07771, 0.00977),
    3: (37.4336, -0.05657, 0.073828, -0.1775, 0.44579, -0.78414, 0.85952, -0.56639, 0.20526, -0.03142),
    4: (-2.775, -0.06458, 0.11421, -0.20054, 0.43191, -0.70293, 0.73701, -0.46954, 0.16653, -0.02513),
    5: (-19.4249, 0.03683, -0.06157, 0.4806, -1.4962, 2.802, -3.2666, 2.3341, -0.93779, 0.16436),
    6: (-84.133, -0.07929, 0.17659, -0.83039, 2.1729, -3.6442, 3.8366, -2.4468, 0.85288, -0.12205),
    7: (-68.9956, -0.09412, 0.058283, -0.0769, -0.03906, 0.21561, -0.30104, 0.22098, -0.08619, 0.014257),
    8: (-78.5603, -0.10566, -0.0633, 0.14493, -0.1158, -0.01104, 0.080123, -0.05372, 0.015323, -0.00169),
    9: (-33.3177, -0.07467, -0.07272, 0.16739, -0.1751, 0.11134, -0.04268, 0.009348, -0.00103, 4.01e-05),
    10: (-52.7367, -0.02946, -0.01999, 0.001824, 0.023755, -0.01913, 0.006921, -0.00133, 0.000133, -5.4e-06),
    11: (-5.8637, -0.09711, 0.05354, -0.02757, 0.006938, 0.00252, -0.00197, 0.000478, -5.2e-05, 2.16e-06),
    12: (-1.0624, -0.12961, 0.064947, -0.02104, 0.00512, -0.00087, 9.59e-05, -6.6e-06, 2.53e-07, -4.2e-09),
    13: (-8.667, -0.06116, 0.024907, -0.00724, 0.001403, -0.00018, 1.56e-05, -8.2e-07, 2.45e-08, -3.2e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.5253, None),  # 1
    (1.7823, 0.748, 1.55),
    (8.4204, 0.0837, None),
    (9.7484, 0.3, 1.67),
    (3.8299, 0.4409, None),  # 5
    (21.9488, 0.3682, 1.65),
    (50.8322, 0.2698, None),
    (4.2464, 0.235, 1.67),
    (3.1929, 0.2431, None),
    (-17.2265, 0.8635, 1.55),  # 10
    (-1.7277, 0.6306, None),
    (-8.0448, 0.5179, 1.54),
    (1.9486, 0.3627, None),
    (INF, 0.21, 1.52),
    (INF, 0.3167, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11550123B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
