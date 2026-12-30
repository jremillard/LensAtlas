"""Miniature camera lens, 7 elements, 4.48 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0656, -0.010902, 0.0053325, -0.015992, 0.0052414, 0.018446, -0.031929, 0.022569, -0.007606, 0.00099486),
    2: (-18.2971, -0.01169, 0.037596, -0.11973, 0.24022, -0.3311, 0.32053, -0.19743, 0.066616, -0.0092252),
    3: (11.715, 0.0020929, 0.08079, -0.35292, 0.83211, -1.277, 1.2869, -0.80429, 0.27736, -0.039837),
    4: (-50.4288, -0.061854, 0.16908, -0.3846, 0.56696, -0.55454, 0.40512, -0.24566, 0.10613, -0.02056),
    6: (-1.1304, -0.1514, 0.19603, -0.37488, 0.59269, -0.54708, 0.26079, -0.066349, 0.026098, -0.011026),
    7: (0.257, -0.063652, -0.13126, 1.1256, -4.7288, 11.854, -18.07, 16.249, -7.8719, 1.574),
    8: (80.9157, 0.020141, 0.022196, -0.18498, 0.65273, -1.5615, 2.6172, -2.965, 2.0175, -0.59427),
    9: (62.9023, 0.010122, -0.097022, 0.64485, -2.6316, 6.6094, -10.385, 9.961, -5.3269, 1.2336),
    10: (16.001, -0.083519, 0.014514, -0.27729, 1.2717, -3.5669, 5.7235, -5.3701, 2.7008, -0.55445),
    11: (85.04, -0.09429, 0.031243, -0.22743, 0.82703, -1.7119, 2.0403, -1.4182, 0.53377, -0.08305),
    12: (9.9227, -0.063813, -0.021354, -0.13314, 0.49664, -0.91418, 0.95573, -0.59071, 0.19967, -0.027939),
    13: (1.37, 0.0067026, -0.044117, 0.052845, -0.049686, 0.03361, -0.016744, 0.0057967, -0.0011732, 0.00010048),
    14: (-0.0083, -0.082541, 0.04181, -0.011709, 0.0028705, -0.00057698, 8.1387e-05, -7.2515e-06, 3.6392e-07, -7.8304e-09),
    15: (-0.0077, -0.10371, 0.042313, -0.01402, 0.0031709, -0.000481, 4.6383e-05, -2.6142e-06, 7.4888e-08, -7.8739e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.8726, 0.6921, 1.55),  # 1
    (7.5296, 0.03, None),
    (7.4017, 0.3575, 1.55),
    (8.6294, 0.1178, None),
    (INF, -0.0868, None),  # 5
    (3.0412, 0.235, 1.67),
    (2.1313, 0.1439, None),
    (9.5171, 0.428, 1.54),
    (-11.1969, 0.308, None),
    (-5.532, 0.3528, 1.67),  # 10
    (-12.0734, 0.2177, None),
    (-11.2473, 0.5106, 1.65),
    (-3.5072, 0.8038, None),
    (-4.2206, 0.5615, 1.54),
    (3.3294, 0.2824, None),  # 15
    (INF, 0.11, 1.52),
    (INF, 0.1853, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11112586B2/table-7")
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
