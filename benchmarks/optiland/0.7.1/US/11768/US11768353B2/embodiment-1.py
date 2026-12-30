"""Miniature camera lens, 4 elements, 2.73 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.01125, -0.19449, 1.743, -10.179, 26.746, -0.6485, -173.96, 387.31, -274.53),
    3: (0.0, -0.18317, -1.043, 12.653, -103.61, 500.02, -1475.9, 2633.8, -2610.6, 1104.5),
    4: (-43.842, -0.4118, 0.19413, -4.3117, 32.612, -146.47, 412.62, -673.59, 577.38, -197.75),
    5: (-99.0, -0.037143, -0.44712, 3.4963, -17.213, 59.529, -134.92, 192.25, -156.62, 55.589),
    6: (2.7366, 0.14094, -0.29466, -0.29957, 5.5695, -21.718, 48.452, -68.547, 57.189, -21.785),
    7: (-0.9001, 0.59356, -1.6599, 4.6257, -9.6537, 14.121, -13.56, 8.2664, -2.9685, 0.48398),
    8: (-23.8952, -0.36287, 0.44986, -0.45568, 0.39587, -0.2415, 0.094774, -0.022806, 0.0030703, -0.00017741),
    9: (-4.9222, -0.21672, 0.23025, -0.19984, 0.12529, -0.054682, 0.016039, -0.0029883, 0.0003173, -1.4555e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.146, None),  # 1
    (1.4654, 0.7466, 1.55),
    (240.0, 0.1924, None),
    (-4.4202, 0.2357, 1.67),
    (-541.5728, 0.2301, None),  # 5
    (-2.4093, 0.7491, 1.55),
    (-0.7138, 0.03, None),
    (3.1811, 0.4786, 1.55),
    (0.675, 0.4184, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.489, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11768353B2/embodiment-1")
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
