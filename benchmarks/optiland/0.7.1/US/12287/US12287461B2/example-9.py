"""Miniature camera lens, 7 elements, 6.48 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.5289, -0.00075362, -0.00061232, 0.00031965, -0.0002219, 7.6587e-05, -1.7029e-05, 2.2931e-06, -1.6309e-07, 4.6966e-09),
    2: (-44.866, 0.014558, -0.014365, 0.0048663, -0.00048548, -0.00020605, 8.4578e-05, -1.359e-05, 1.0663e-06, -3.3691e-08),
    3: (80.594, 0.031435, -0.02555, 0.010871, -0.0020059, -5.1785e-05, 9.7582e-05, -1.9059e-05, 1.6488e-06, -5.6465e-08),
    4: (-2.9929, 0.026209, -0.020345, 0.0080257, -0.00055179, -0.0005717, 0.00021885, -3.6397e-05, 2.9734e-06, -9.646e-08),
    5: (-4.879, 0.010737, -0.0062363, -0.0014798, 0.0025579, -0.0010554, 0.00022868, -2.7259e-05, 1.5222e-06, -2.1183e-08),
    6: (51.5823, 0.022953, -0.064776, 0.054868, -0.02586, 0.0075287, -0.0013908, 0.0001588, -1.0239e-05, 2.8658e-07),
    7: (0.5392, 0.038658, -0.072498, 0.05716, -0.024136, 0.0056339, -0.00068785, 3.4566e-05, 0.0, 0.0),
    8: (86.638, 0.0037516, -0.016001, 0.011471, -0.0055077, 0.0015838, -0.00023607, 1.4113e-05, 0.0, 0.0),
    9: (-2.8662, -0.025984, 0.0089984, 0.0046001, -0.0061704, 0.0029453, -0.00064226, 5.1818e-05, 0.0, 0.0),
    10: (0.4771, -0.047253, 0.018228, -0.0049545, -0.00034853, 0.00056343, -3.0853e-05, -3.3103e-05, 0.0, 0.0),
    11: (98.9277, -0.022123, -0.0026319, 0.0025821, -0.00368, 0.001633, -0.0002795, 0.0, 0.0, 0.0),
    12: (-98.9368, -0.051705, 0.029405, -0.021068, 0.010495, -0.0036881, 0.00082231, -0.00010028, 5.2462e-06, 0.0),
    13: (-99.0, -0.09288, 0.024163, -0.0088351, 0.0044007, -0.0018044, 0.00039525, -3.1655e-05, 0.0, 0.0),
    14: (-15.5928, -0.041726, 0.0058539, -0.00039123, -0.00021375, 7.0301e-05, -8.9324e-06, 4.3214e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.375, 1.2918, 1.55),  # 1
    (10.7829, 0.1, None),
    (27.1026, 0.32, 1.67),
    (7.3008, 0.2343, None),
    (3.7109, 1.0628, 1.55),  # 5
    (17.751, 0.025, None),
    (7.4975, 0.5547, 1.55),
    (28.4169, 0.025, None),
    (3.229, 0.3549, 1.67),
    (2.1453, 1.0231, None),  # 10
    (25.8807, 0.96, 1.67),
    (17.1685, 0.3135, None),
    (6.9318, 0.75, 1.55),
    (3.342, 0.1931, None),
    (INF, 0.21, 1.52),  # 15
    (INF, 0.5819, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12287461B2/example-9")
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
