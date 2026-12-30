"""Miniature camera lens, 6 elements, 2.07 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-115.0, 0.135, -0.0914, 0.0316, -0.00774, 0.000834, 0.000301),
    2: (-269.0, 0.0873, -0.112, 0.00281, 0.11, -0.0977, 0.0295),
    3: (0.867, -0.112, -0.592, 0.922, -1.1, 0.734, -0.172),
    4: (4.69, -0.39, -0.357, 0.802, -6.67, -3.42, -0.851),
    6: (49.0, -0.0407, -0.228, -1.37, 5.99, -0.114, 1.49e-08),
    7: (1.67, -0.0775, -1.43, -0.459, 6.58, -1.7, 1.74),
    8: (17.3, -0.165, -1.75, 2.17, 5.04, -0.18, 0.426),
    9: (0.0, -0.15, -0.562, 1.5, -1.48, 1.04, 0.127),
    10: (1.83, 0.0369, 0.0201, -0.0852, 0.146, 0.0414, -0.0758),
    11: (-0.801, 0.347, -0.397, 0.46, -0.0557, -0.082, 0.0172),
    12: (-2200000.0, -0.0793, 0.0107, 0.00909, 0.000274, -0.000833, 4.76e-05),
    13: (-6.25, -0.0973, 0.0618, -0.0347, 0.0107, -0.00166, 0.000104),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.841, 0.376, 1.545),  # 1
    (-5.019, 0.03, None),
    (1.179, 0.46, 1.565),
    (1.315, 0.15, None),
    (INF, 0.03, None),  # 5
    (16.895, 0.37, 1.545),
    (-1.693, 0.03, None),
    (-2.908, 0.2, 1.651),
    (-77.824, 0.225, None),
    (-3.358, 0.6, 1.545),  # 10
    (-0.74, 0.175, None),
    (11.744, 0.681, 1.541),
    (0.973, 0.263, None),
    (INF, 0.11, 1.517),
    (INF, 0.355, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9817215B2/table-9")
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
