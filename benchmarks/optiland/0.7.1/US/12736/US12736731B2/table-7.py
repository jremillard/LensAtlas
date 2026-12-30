"""Miniature camera lens, 6 elements, 1.38 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.069  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.26922, -0.0065309, 0.0065483, 7.0913e-07, 7.5697e-05, 0.00016836, 5.4661e-05),
    2: (0.0, 0.16352, -0.0082064, 0.0010205, -0.00015568, -9.4174e-05, 4.6998e-05, 9.0757e-06),
    3: (0.0, -0.023583, 0.00019239, -0.00061602, 2.1445e-05, -5.8011e-06, 2.5308e-05, -4.442e-06),
    4: (0.0, -0.070578, 0.0074692, -0.0011089, 2.3816e-05, -2.2994e-05, 7.2955e-06, 2.0594e-05),
    5: (0.0, -0.077468, -0.00053639, 9.5329e-05, -0.0001275, 1.1351e-05, 2.2282e-05, 6.6044e-07),
    6: (0.0, -0.05327, -0.0073123, 0.00037737, -0.00024031, -4.7558e-05, 1.9073e-05, -8.8679e-07),
    7: (-1.0, 0.15556, -0.016048, 0.0091178, -0.0024387, -0.00017633, 0.00011447, -9.9645e-05),
    8: (-1.0, -0.012256, 0.033919, 0.014764, -0.00069962, 0.00056132, 0.00035281, -9.1916e-05),
    9: (0.0, -0.49514, 0.012081, 0.0074383, -0.0040352, 0.0027761, -0.00054058, -0.00021281),
    10: (-1.0, 0.35411, -0.03518, 0.0062496, -0.0075297, 0.0046737, -0.00054497, -0.00058916),
    11: (-1.0, -1.7596, 0.4127, -0.10728, 0.035434, -0.019493, 0.014959, -0.0058271),
    12: (-1.0, -3.5739, 0.64909, -0.20739, 0.096065, -0.027695, 0.013137, -0.009212),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-0.9072, 0.2682, 1.647),  # 1
    (-1.2855, 0.01, None),
    (1.101, 0.2875, 1.537),
    (9.7297, 0.2344, None),
    (1.7455, 0.2542, 1.537),  # 5
    (-10.6372, 0.457, None),
    (-0.3751, 0.2054, 1.647),
    (-0.72, 0.0155, None),
    (3.715, 0.1263, 1.647),
    (-0.9098, 0.01, None),  # 10
    (0.9057, 0.2542, 1.537),
    (0.5726, 0.2, None),
    (INF, 0.21, 1.51),
    (INF, 0.2211, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12736731B2/table-7")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["f1"] = focal_length(build(ROWS[0:2], first=1))
out["f2"] = focal_length(build(ROWS[2:4], first=3))
out["f3"] = focal_length(build(ROWS[4:6], first=5))
out["f4"] = focal_length(build(ROWS[6:8], first=7))
out["f5"] = focal_length(build(ROWS[8:10], first=9))
out["f6"] = focal_length(build(ROWS[10:12], first=11))
print(json.dumps(out))
