"""Miniature camera lens, 6 elements, 5.99 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.3082, 0.0090951, -0.0048627, 0.017754, -0.015114, -0.0025591, 0.01778, -0.015586, 0.0060877, -0.0009633),
    2: (25.1341, -0.0070716, 0.10583, -0.23205, 0.40605, -0.55361, 0.51433, -0.29824, 0.096277, -0.013097),
    3: (-41.1914, -0.096634, 0.27966, -0.38094, 0.27388, -0.026603, -0.12996, 0.11137, -0.038224, 0.0048673),
    4: (-70.0369, 0.034869, -0.049186, 0.27493, -0.74506, 1.0515, -0.80331, 0.26651, 0.016944, -0.02509),
    5: (-13.2925, -0.080088, -0.26988, 2.8107, -15.345, 47.635, -91.845, 106.7, -68.263, 18.479),
    6: (-76.5665, -0.49221, 2.4561, -8.5809, 22.18, -40.713, 50.116, -39.687, 18.445, -3.8248),
    7: (-46.3318, -0.38076, 1.298, -3.0546, 4.3203, 0.12977, -11.559, 18.404, -12.569, 3.3417),
    8: (-17.1824, -0.28241, 0.79702, -2.3622, 6.2472, -11.322, 13.535, -10.221, 4.3841, -0.80849),
    9: (0.0, -0.0051761, -0.026465, 0.063961, -0.13165, 0.1887, -0.14749, 0.062204, -0.01342, 0.0011634),
    10: (0.0, 0.00029744, 0.011438, -0.038968, 0.053091, -0.04703, 0.028812, -0.011289, 0.002451, -0.00022044),
    11: (-17.6124, -0.043995, 0.016919, 0.016514, -0.021615, 0.01091, -0.0030131, 0.00047492, -4.0032e-05, 1.4004e-06),
    12: (0.0, -0.07334, 0.037179, -0.026803, 0.019146, -0.0099453, 0.0032732, -0.00065117, 7.1675e-05, -3.3075e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.5288, 1.1513, 1.55),  # 1
    (-12.4629, 0.1168, None),
    (-9.4432, 0.24, 1.67),
    (3.911, 0.6014, None),
    (-5.8547, 0.2722, 1.67),  # 5
    (-2.7606, 0.0595, None),
    (-6.2739, 0.24, 1.55),
    (4.245, 0.5872, None),
    (-12.3015, 0.2543, 1.55),
    (21.3961, 0.5087, None),  # 10
    (-15.0, 0.6489, 1.64),
    (-30.0, 0.0839, None),
    (INF, 0.11, 1.52),
    (INF, 0.5658, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11698514B2/table-34")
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
