"""Miniature camera lens, 6 elements, 3.56 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.001742, 0.03247, -0.14654, 0.44321, -0.84892, 0.89183, -0.5015, 0.0, 0.0),
    2: (0.0, -0.08884, 0.033112, 0.10195, -0.73589, 1.8591, -3.3262, 4.2613, -2.4589, 0.0),
    3: (0.0, -0.01565, 0.31298, -0.02512, -1.7422, 6.1245, -11.413, 12.794, -6.1219, 0.0),
    4: (0.0, 0.027343, 0.6052, -1.7213, 6.7759, -20.425, 39.329, -41.265, 19.381, 0.0),
    5: (0.0, -0.37574, 0.93332, -8.8647, 59.878, -269.14, 771.84, -1360.2, 1341.4, -566.21),
    6: (0.0, -0.26119, 0.068376, 0.40562, -2.7361, 7.8886, -12.368, 10.468, -3.5156, 0.0),
    7: (-28.5826, -0.10589, -0.28923, 1.1283, -2.0649, 1.9843, -0.39906, -0.97818, 0.81985, -0.19543),
    8: (-24.1605, -0.10947, -0.43249, 1.5679, -3.0192, 3.8201, -3.0113, 1.4, -0.35096, 0.036595),
    9: (-51.086, 0.15152, -0.50214, 0.54351, -0.40432, 0.18804, -0.04766, 0.004839, 0.000284, -7.6e-05),
    10: (95.0, 0.18195, -0.38907, 0.30654, -0.1414, 0.026039, 0.007687, -0.00514, 0.001022, -7.2e-05),
    11: (-1.4223, -0.01922, -0.02488, 0.040093, -0.01621, 0.002919, -0.00018, -1.8e-05, 3.34e-06, -1.5e-07),
    12: (21.4768, -0.14669, 0.08954, -0.04296, 0.016351, -0.00445, 0.000757, -7.3e-05, 3.44e-06, -5.5e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.1987, 0.573, 1.55),  # 1
    (4.8663, 0.0776, None),
    (-6.9424, 0.2, 1.68),
    (20.974, 0.1867, None),
    (8.6008, 0.193, 1.65),  # 5
    (9.2638, 0.3054, None),
    (-7.0325, 0.326, 1.55),
    (-4.7042, 0.3929, None),
    (3.8909, 0.383, 1.62),
    (-5918.09, 0.4989, None),  # 10
    (-1.4317, 0.3579, 1.54),
    (15.361, 0.1037, None),
    (INF, 0.11, 1.52),
    (INF, 0.29, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11886039B2/table-13")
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
