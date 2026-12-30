"""Wide-angle lens, 6 elements, 3.18 mm, f/2.4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.12182, 0.16751, -2.2294, 15.72, -71.48, 213.51, -403.39, 435.51, -203.52),
    2: (0.0, -0.12705, -0.61822, 5.0964, -27.801, 96.612, -208.67, 272.58, -196.97, 60.57),
    3: (-99.0, -0.055339, -0.11165, -0.45523, 2.96, -8.0328, 13.394, -13.666, 7.8489, -1.9033),
    4: (0.0, 0.39683, -2.1894, 6.6509, -13.814, 19.466, -18.306, 11.329, -4.6401, 1.276),
    5: (-14.69, 0.2155, -1.7873, 5.253, -10.928, 15.513, -14.496, 8.4499, -2.7582, 0.38262),
    6: (0.0, -0.096311, -0.12456, 0.23514, -0.27171, 0.25678, -0.18263, 0.084735, -0.022387, 0.0026148),
    7: (-99.0, 0.0053791, -0.59291, 1.4515, -1.8959, 1.6131, -0.9049, 0.31988, -0.064302, 0.0055823),
    8: (0.0, 0.5452, -2.1848, 4.9652, -8.0822, 9.7678, -8.9291, 6.2875, -3.4775, 1.5311),
    9: (0.0, 0.76027, -2.0569, 3.9491, -5.3876, 5.0274, -2.8856, 0.5565, 0.59847, -0.63484),
    10: (-1.0, -0.017267, 0.0052404, 0.063014, -0.13982, 0.1794, -0.16826, 0.12271, -0.068352, 0.028016),
    11: (-1.0, -0.24199, 0.035646, 0.13022, -0.19793, 0.15545, -0.079389, 0.028196, -0.0071549, 0.0013075),
    12: (-1.0, -0.4169, 0.29342, -0.17672, 0.080495, -0.02702, 0.0066844, -0.0012241, 0.00016614, -1.6626e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.7081, 0.2785, 1.62),  # 1
    (25.0328, 0.0904, None),
    (23.3024, 0.6451, 1.55),
    (-1.7209, 0.03, None),
    (4.9856, 0.22, 1.67),  # 5
    (2.1928, 0.307, None),
    (-15.7791, 0.2882, 1.62),
    (-14.4204, 0.0912, None),
    (-2.4229, 1.2594, 1.55),
    (-1.3389, 0.03, None),  # 10
    (1.2327, 0.5825, 1.54),
    (0.7745, 0.8563, None),
    (INF, 0.21, 1.52),
    (INF, 0.697, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12566317B2/table-7")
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
