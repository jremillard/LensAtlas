"""Wide-angle lens, 4 elements, 1.51 mm, f/1.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.076  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.023757, -0.0072283, 0.001382, -0.00016669, 1.2338e-05, -5.0722e-07, 8.8125e-09),
    2: (-0.7475, 0.025422, 0.087594, -0.1632, 0.14784, -0.075523, 0.020181, -0.0021608),
    3: (-43.611, -0.037117, 0.01113, -0.064491, 0.12129, -0.10089, 0.041578, -0.0068791),
    4: (0.0, -0.029738, -0.053272, 0.64035, -2.1272, 3.5357, -2.8668, 0.9116),
    6: (10.7649, -0.055391, 0.028572, -0.035312, 0.027512, -0.012867, 0.0044917, -0.00078006),
    7: (-0.0069, -0.10383, 0.033561, 0.024952, -0.055329, 0.03931, -0.013183, 0.0017516),
    8: (-0.4098, -0.099204, 0.048038, -0.02624, 0.0090335, -0.0019715, 0.00024638, -1.3575e-05),
    9: (-1.2053, 0.050984, -0.019611, 0.0048247, -0.0014225, 0.00034463, -4.6596e-05, 2.5287e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1068.439, 0.8106, 1.53),  # 1
    (1.4792, 1.2393, None),
    (11.0136, 0.7533, 1.62),
    (45.6866, 0.1107, None),
    (INF, 0.3494, None),  # 5
    (5.6161, 1.4764, 1.53),
    (-2.8804, 0.4712, None),
    (1.8061, 2.0, 1.53),
    (7.6725, 0.6995, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.401, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11269159B2/embodiment-6")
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
