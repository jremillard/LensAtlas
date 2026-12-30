"""Miniature camera lens, 8 elements, 5.364 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.3093, 0.0053764, 0.020425, -0.1159, 0.20804, -0.23995, 0.17315, -0.075531, 0.018163, -0.0018409),
    2: (-47.591, -0.12191, 0.49799, -1.3551, 1.9192, -1.5718, 0.77544, -0.22603, 0.035076, -0.002108),
    3: (-5.5822, -0.29237, 1.0497, -2.4028, 3.3303, -2.9344, 1.6578, -0.58069, 0.11443, -0.0096544),
    4: (-65.416, 0.078094, -0.37637, 0.84918, -1.3785, 1.4905, -1.0195, 0.42331, -0.097627, 0.0096187),
    5: (10.775, 0.11293, -0.87728, 2.0227, -2.797, 2.6192, -1.6048, 0.60252, -0.12388, 0.010422),
    6: (-73.893, 0.25199, -1.3676, 3.2395, -4.5093, 4.0662, -2.3717, 0.85614, -0.17349, 0.015099),
    7: (-65.965, 0.23449, -1.2109, 2.1905, -2.4129, 1.8827, -1.0482, 0.39236, -0.087693, 0.0088616),
    8: (-4.8298, -0.28933, 1.0506, -3.5785, 7.3525, -9.4394, 7.8733, -4.1739, 1.2809, -0.17241),
    9: (-685.5, 0.03755, 0.83965, -2.8249, 4.6022, -4.6803, 3.0345, -1.1995, 0.26091, -0.023806),
    10: (96.366, 0.093947, 0.27587, -1.2634, 1.8897, -1.7049, 1.021, -0.3946, 0.087693, -0.008375),
    11: (-10.977, -0.016146, 0.01679, -0.01758, -0.071923, 0.32166, -0.40066, 0.22205, -0.058048, 0.0058597),
    12: (-4.0067, -0.013164, -0.0031169, 0.13057, 0.0046227, -0.48105, 1.1491, -1.2311, 0.61542, -0.11709),
    13: (-99.0, -0.15214, -0.076312, 0.44218, -1.4279, 2.7101, -3.0723, 2.074, -0.77216, 0.1218),
    14: (-17.116, -0.11333, 0.079455, -0.056717, -0.043741, 0.10999, -0.094051, 0.042723, -0.010349, 0.0010599),
    15: (-15.89, -0.23591, 0.20753, -0.087227, -0.06189, 0.088277, -0.046268, 0.012188, -0.0013312, 1.5038e-05),
    16: (-99.0, -0.19152, 0.13043, -0.055552, -0.0030027, 0.016261, -0.0090535, 0.0026821, -0.0004405, 3.1037e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.93, 0.574, 1.545),  # 1
    (3.24, 0.059, None),
    (6.019, 0.207, 1.67),
    (3.82, 0.052, None),
    (4.929, 0.498, 1.545),  # 5
    (-4.324, 0.032, None),
    (3.136, 0.265, 1.67),
    (2.407, 0.241, None),
    (-8.799, 0.234, 1.661),
    (12.382, 0.12, None),  # 10
    (2.458, 0.368, 1.661),
    (4.484, 0.815, None),
    (-9.524, 0.5, 1.545),
    (3.74, 0.244, None),
    (10.233, 0.36, 1.545),  # 15
    (7.787, 0.255, None),
    (INF, 0.21, 1.5168),
    (INF, 0.55, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12055683B2/embodiment-2")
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
