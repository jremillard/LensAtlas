"""Miniature camera lens, 6 elements, 3.99 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0074, -0.0030877, -0.0037795, -0.0016252, -0.00047276, -0.00010462, 3.2937e-05, 5.4063e-05, 6.091e-05, 4.7898e-05),
    2: (84.4872, -0.017132, -0.0041822, -0.0010833, -0.00011427, 5.5572e-05, 5.3268e-05, 2.2423e-05, -4.6102e-06, -1.8199e-05),
    3: (10.0245, 0.043228, 0.0031955, 0.00041342, 0.00017791, 3.226e-05, 3.1897e-05, 4.3688e-05, 4.8251e-05, 4.5919e-05),
    4: (-79.9938, 0.038797, 0.0028996, 0.00030366, 8.8672e-05, 2.3846e-05, 4.6021e-07, 8.4164e-06, 1.8298e-06, 6.3516e-06),
    5: (83.4797, -0.11547, -0.0027705, 8.5777e-05, 7.5644e-05, 2.4377e-06, 5.2186e-06, -1.631e-05, 6.6658e-06, -5.2308e-06),
    6: (49.9585, -0.14414, 0.0036161, 0.0022286, 0.00019675, 0.00014765, -6.0528e-06, -1.1484e-06, 1.4099e-06, -1.4665e-06),
    7: (-24.641, -0.071381, 0.026604, -0.0058075, -0.00068101, 0.0013683, -0.00014692, 5.5666e-05, -9.147e-06, -4.4027e-05),
    8: (-1.0767, 0.78242, -0.069111, -0.0049608, -0.0060947, 0.0078644, -0.0033618, 0.0018781, -0.00029862, 0.00063811),
    9: (90.0, -0.3774, 0.073622, -0.014823, 0.0064722, -0.0011729, -0.0014577, 0.0011339, -0.001503, 0.0010119),
    10: (12.803, -0.18799, 0.11813, -0.026612, 0.0089918, 0.00094677, -3.3754e-05, -0.0007319, -0.0012895, 0.00054966),
    11: (-48.3857, -0.093902, 0.16757, -0.061983, 0.0077932, 0.0033279, -0.0060312, 0.0035825, -0.00070137, -0.00086299),
    12: (-0.7521, -2.5078, 0.49046, -0.079277, 0.016229, 0.012413, 0.0032152, 0.0029986, -0.0079674, 0.0030349),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.37, 0.476, 1.55),  # 1
    (13.6569, 0.1923, None),
    (-7.0124, 0.21, 1.67),
    (8.7546, 0.3994, None),
    (-8.1095, 0.3169, 1.64),  # 5
    (-12.7648, 0.4, None),
    (-2.3513, 0.58, 1.55),
    (-0.9212, 0.06, None),
    (-59.0558, 0.41, 1.55),
    (-7.362, 0.0728, None),  # 10
    (-2.0693, 0.43, 1.54),
    (2.2282, 0.5564, None),
    (INF, 0.21, 1.52),
    (INF, 0.5162, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12461430B2/table-11")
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
