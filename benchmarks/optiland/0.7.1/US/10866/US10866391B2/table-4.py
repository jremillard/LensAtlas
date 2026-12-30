"""Wide-angle lens, 4 elements, 2.12 mm, f/1.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-9.9638, 0.038449, -0.0099796, 0.0018777, -0.00022314, 1.6022e-05, -6.1816e-07, 9.7029e-09),
    2: (-4.2257, 0.082259, -0.035945, 0.0093429, -0.001262, 3.5224e-05, 8.7741e-06, -6.5058e-07),
    3: (-1.5677, -0.067926, 0.08602, -0.083997, 0.043788, -0.013274, 0.0022629, -0.00016846),
    4: (-3.0417, 0.054191, -0.096357, 0.39374, -0.75058, 0.75523, -0.38767, 0.082335),
    6: (-11.8823, -0.0035039, -0.00011097, -0.0019807, 0.0018783, -0.00088957, 0.00022841, -2.226e-05),
    7: (-0.5463, -0.0074744, -0.0093078, 0.02239, -0.016684, 0.0061923, -0.0011695, 8.981e-05),
    8: (-5.8041, 0.023178, -0.016282, 0.010797, -0.0040245, 0.00075234, -7.1217e-05, 2.7274e-06),
    9: (-9.3152, 0.032462, -0.035755, 0.023421, -0.008312, 0.0015393, -0.00014423, 5.4115e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.6351, 0.8404, 1.53),  # 1
    (25.0907, 0.05, None),
    (1.2925, 0.7981, 1.62),
    (1.8989, 0.5363, None),
    (INF, 0.5908, None),  # 5
    (6.2775, 2.0076, 1.53),
    (-1.781, 0.0769, None),
    (2.3082, 0.7619, 1.53),
    (2.9396, 1.5171, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.3284, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10866391B2/table-4")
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
