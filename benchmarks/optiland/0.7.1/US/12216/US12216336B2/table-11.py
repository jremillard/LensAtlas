"""Wide-angle lens, 9 elements, 3.31 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.036446, -0.0098729, 0.0027003, -0.00051305, 6.3195e-05, -4.4175e-06, 1.3179e-07),
    2: (0.0, 0.0082553, -0.004129, 0.0015854, -0.00043037, 6.3429e-05, -4.6841e-06, 1.3766e-07),
    3: (0.0, -0.049977, 0.0097581, -0.0022285, 0.0051838, -0.0049882, 0.0015547, -0.00016511),
    4: (0.0, 0.0028326, 0.064794, -0.12591, 0.25605, -0.25763, 0.13725, -0.028877),
    5: (0.0, 0.0041456, 0.023463, -0.050898, 0.095277, -0.10291, 0.060593, -0.015761),
    6: (0.0, 0.0029786, -0.0051968, 0.034664, -0.060666, 0.05668, -0.024407, 0.0031586),
    8: (0.0, -0.0046323, -0.001204, -0.011774, 0.021946, -0.023237, 0.011911, -0.0022606),
    9: (0.0, -0.051525, -0.013998, 0.026668, -0.034525, 0.024199, -0.0094823, 0.0016027),
    10: (0.0, -0.044482, -0.037311, 0.03024, -0.012464, 0.0019373, 0.00048806, -0.0001449),
    11: (0.0, -0.044489, -0.014406, 0.017007, -0.0078194, 0.0019675, -0.00020139, 8.3342e-07),
    12: (0.0, -0.089316, 0.064916, -0.030983, 0.0095321, -0.0018063, 0.00019432, -9.2837e-06),
    13: (0.0, -0.16196, 0.071046, -0.02024, 0.0028291, 8.0617e-05, -6.9191e-05, 5.4863e-06),
    14: (-1.2034, -0.066804, 0.0048363, 0.0030981, -0.0015377, 0.00031949, -3.2155e-05, 1.2818e-06),
    15: (0.0, 0.03685, -0.033717, 0.013538, -0.0027359, 0.00028438, -1.3295e-05, 1.5055e-07),
    16: (-0.8444, -0.13267, 0.0037977, 0.010095, -0.0032, 0.00045146, -3.1343e-05, 8.5975e-07),
    17: (-1.0038, -0.16624, 0.047672, -0.0076583, 0.00070038, -3.4636e-05, 7.7946e-07, -3.851e-09),
    18: (-1.0764, -0.052463, 0.028615, -0.0061444, 0.00069646, -4.3502e-05, 1.416e-06, -1.8795e-08),
    19: (0.0, -0.031351, 0.0074008, -0.0010791, 9.3281e-05, -4.7933e-06, 1.3608e-07, -1.6475e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2760.4806, 0.5891, 1.57),  # 1
    (4.6699, 0.3732, None),
    (1.9633, 0.3111, 1.67),
    (1.8527, 0.6941, None),
    (9.4373, 0.3428, 1.54),  # 5
    (-24.6883, 0.03, None),
    (INF, 0.2286, None),
    (-500.0, 0.7101, 1.54),
    (-3.3979, 0.377, None),
    (10.3563, 0.3062, 1.67),  # 10
    (6.9552, 0.1283, None),
    (6.3384, 0.6118, 1.54),
    (4.3835, 0.2712, None),
    (2.366, 0.9671, 1.54),
    (-4.3852, 0.4702, None),  # 15
    (2.7109, 0.25, 1.67),
    (2.3122, 0.4357, None),
    (-3.8775, 0.25, 1.67),
    (6.3087, 0.2038, None),
    (INF, 0.21, 1.52),  # 20
    (INF, 0.54, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12216336B2/table-11")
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
