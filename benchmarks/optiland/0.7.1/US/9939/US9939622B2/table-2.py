"""US9939622B2/table-2: microscope system, 28 elements, 6.93 mm, NA 1.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 18.711

ROWS = [  # radius, thickness, index
    (-64.7513, 1.9637, 1.63779),  # 1
    (-22.3172, 0.8, 1.80106),
    (23.6041, 5.566, 1.63779),
    (79.6584, 11.383, None),
    (-20.1176, 3.819, 1.5691),  # 5
    (58.8374, 8.7784, 1.71303),
    (-31.427, 0.5, None),
    (-58480.0, 3.5938, 1.88306),
    (-65.6698, 0.1, None),
    (337.4047, 1.307, 1.88306),  # 10
    (11880.0, 0.1, None),
    (29.2843, 4.501, 1.63779),
    (64.0677, 0.8, 1.43876),
    (29.798, 12.191, None),
    (-36.5095, 0.8, 1.43876),  # 15
    (98.1191, 36.808, None),
    (111.4467, 0.8, 1.49702),
    (42.819, 12.023, None),
    (-24.2196, 0.8, 1.63779),
    (-173.91, 5.369, 1.49702),  # 20
    (-45.2239, 0.109, None),
    (-703.136, 18.873, 1.43876),
    (-27.2708, 1.141, 1.63779),
    (-34.7482, 0.1, None),
    (5115.0895, 14.175, 1.43876),  # 25
    (-42.4238, 0.8, 1.75504),
    (-98.172, 0.1, None),
    (175.818, 18.283, 1.43876),
    (-49.6803, 0.8, 1.75504),
    (-120.4805, 1.9, 1.84676),  # 30
    (-102.8362, 0.1, None),
    (63.7105, 21.32, 1.43876),
    (-104.0431, 0.8, 1.63779),
    (53.7158, 18.272, 1.43876),
    (-224.5778, 0.1, None),  # 35
    (335.2667, 5.076, 1.67276),
    (-306.7391, 0.1, None),
    (INF, 2.0, 1.5229),
    (INF, 0.1, None),
    (62.7471, 8.14, 1.5691),  # 40
    (203.5789, 0.1, None),
    (28.0325, 24.958, 1.5691),
    (33.6237, 0.671, None),
    (15.463, 14.37, 1.88306),
    (6.4511, 0.512, 1.51635),  # 45
    (INF, 0.5, 1.51486),
    (INF, 0.17, 1.52347),
    (INF, -0.65426, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9939622B2/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["fg1"] = value(build(ROWS[31:45]).paraxial.f2())
out["fg2"] = value(build(ROWS[16:31]).paraxial.f2())
out["fg3"] = value(build(ROWS[0:16]).paraxial.f2())
print(json.dumps(out))
