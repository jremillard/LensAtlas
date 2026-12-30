"""Miniature camera lens, 6 elements, 4.7 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.28745, -0.0012861, 0.022387, -0.033475, 0.031551, -0.017197, 0.0051286, -0.00065649),
    2: (5.748, -0.044454, 0.0079181, -0.0040716, 0.0071373, -0.0058236, 0.0019332, -0.0002528),
    3: (11.841, -0.10125, 0.024679, 0.070456, -0.078757, 0.036665, -0.0082136, 0.00073748),
    4: (6.5788, -0.066731, 0.011473, 0.083763, -0.06202, -0.0076845, 0.02266, -0.0063761),
    5: (70.11, -0.041108, -0.089932, 0.26236, -0.4085, 0.33652, -0.1439, 0.024654),
    6: (-216.77, -0.089213, 0.071665, -0.062889, 0.018726, 0.0031288, -0.0038469, 0.00067061),
    7: (-8.8234, -0.10393, 0.086356, -0.062239, 0.030391, -0.0096741, 0.0016477, -0.00010964),
    8: (-9.0439, -0.089824, 0.055535, -0.029965, 0.010525, -0.0024968, 0.00034782, -2.0332e-05),
    9: (6.3295, -0.025017, -0.008713, 0.010908, -0.0060476, 0.0015311, -0.00017535, 7.4484e-06),
    10: (-4.1141, -0.0073459, -0.0066357, 0.0055416, -0.0014238, 0.00018203, -1.1991e-05, 3.2593e-07),
    11: (-2.8583, -0.038377, 0.0036326, 0.0029664, -0.00081784, 9.0089e-05, -4.7027e-06, 9.5805e-08),
    12: (-103.92, -0.025321, 0.0033688, -0.00010717, -6.7343e-05, 8.9339e-06, -3.9423e-07, 5.7703e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.985, 0.859, 1.6031),  # 1
    (4.614, 0.172, None),
    (5.553, 0.203, 1.6614),
    (3.59, 0.516, None),
    (12.373, 0.378, 1.5439),  # 5
    (12.367, 0.309, None),
    (2.388, 0.251, 1.6355),
    (2.412, 0.445, None),
    (11.843, 0.646, 1.5439),
    (-2.415, 0.716, None),  # 10
    (-1.977, 0.242, 1.5352),
    (8.819, 0.4, None),
    (INF, 0.21, 1.5168),
    (INF, 0.253, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10816771B2/table-1")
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
