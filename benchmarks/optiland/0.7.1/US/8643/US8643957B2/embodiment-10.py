"""Miniature camera lens, 6 elements, 3.17 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.4853, -0.0049313, 0.25854, -1.1337, 1.1155, 2.0282, -3.6199),
    3: (1.0, -0.048992, -0.035328, 0.37721, -1.2611, 0.66948, -0.34242),
    4: (-1.0, -0.15686, 0.54703, -1.1783, 1.0907, 0.014439, -1.9141),
    5: (-1.0, -0.26283, 0.37025, -0.28678, -0.0040089, -0.27815, 0.11117),
    6: (-15.765, -0.19495, -0.030758, 0.094516, -0.13927, -0.11048, 0.12588),
    7: (1.0, -0.043621, -0.17021, 0.044012, -0.0037349, 0.0033075, 0.0023096),
    8: (-1.7609, 0.35885, -0.88143, 1.1285, -0.92893, 0.59303, -0.19935),
    9: (-2.9553, 0.13545, -0.27205, 0.332, -0.24243, 0.13011, -0.032696),
    10: (1.0, -0.15805, 0.1621, -0.095007, 0.014739, 0.00089022, -0.00022411),
    11: (-5.5602, -0.073743, -0.0090893, 0.10503, -0.085651, 0.026146, -0.0026353),
    12: (-29.482, -0.1367, 0.034528, -0.005888, 0.00066908, 0.00021345, -4.6476e-05),
    13: (-4.6878, -0.079511, 0.024007, -0.0062868, 0.0011006, -0.00012191, 6.0132e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.074, None),  # 1
    (2.213, 0.446, 1.592),
    (22.98, 0.102, None),
    (21.427, 0.211, 1.64),
    (5.214, 0.169, None),  # 5
    (3.675, 0.46, 1.544),
    (-24.449, 0.341, None),
    (-0.851, 0.21, 1.64),
    (-1.484, 0.05, None),
    (5.831, 0.784, 1.544),  # 10
    (-0.986, 0.089, None),
    (2.769, 0.427, 1.535),
    (0.714, 0.5, None),
    (INF, 0.2, 1.517),
    (INF, 0.2, None),  # 15
    (INF, 0.2, 1.517),
    (INF, 0.23, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8643957B2/embodiment-10")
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
