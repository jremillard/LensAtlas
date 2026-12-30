"""Miniature camera lens, 5 elements, 7.88 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0954, -0.0048962, -0.0049012, 0.0055928, -0.0045256, -0.0019745, 0.0057671, -0.0042334, 0.0014092, -0.00018616),
    2: (-74.5808, -0.01081, 0.018089, -0.034203, 0.058716, -0.064742, 0.044847, -0.019053, 0.0045431, -0.00046873),
    4: (-99.0, -0.071771, 0.096127, 0.10776, -0.55149, 1.0994, -1.3476, 1.0136, -0.42566, 0.076128),
    5: (1.4376, -0.053256, 0.25951, -0.80633, 3.499, -10.157, 18.64, -20.908, 13.103, -3.5106),
    6: (92.7708, -0.040028, 0.10687, -0.2585, 0.97551, -2.3031, 3.2578, -2.7556, 1.2889, -0.25641),
    7: (95.7903, -0.024698, 0.15449, -0.45482, 1.2306, -2.1663, 2.3982, -1.632, 0.62411, -0.10246),
    8: (84.56, 0.011933, -0.058809, 0.092867, -0.08432, 0.047333, -0.016437, 0.003468, -0.00041107, 2.112e-05),
    9: (0.7092, 0.068204, -0.15255, 0.15148, -0.093315, 0.036177, -0.008548, 0.0011872, -8.938e-05, 2.8397e-06),
    10: (-0.3572, 0.081896, -0.16082, 0.17353, -0.10894, 0.043988, -0.011401, 0.001821, -0.00016277, 6.2219e-06),
    11: (-99.0, -0.040216, 0.027196, -0.013799, 0.007907, -0.0033696, 0.00088016, -0.00013542, 1.1363e-05, -4.0217e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.7535, 1.0035, 1.55),  # 1
    (10.1043, 0.4091, None),
    (INF, 0.0918, None),
    (27.8949, 0.3, 1.67),
    (2.9142, 0.7297, None),  # 5
    (15.7018, 0.3, 1.55),
    (14.1361, 1.1714, None),
    (-18.8217, 0.7365, 1.67),
    (-4.3369, 0.2173, None),
    (-2.2424, 0.36, 1.54),  # 10
    (-14.4088, 1.4307, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11029495B2/table-1")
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
