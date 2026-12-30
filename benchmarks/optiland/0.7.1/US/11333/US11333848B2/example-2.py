"""Miniature camera lens, 4 elements, 3.64 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.1435, 0.047963, 0.046242, -0.13897, 0.22187, -0.18342, 0.00017905),
    3: (-90.0, 0.017252, -0.20286, -0.68969, 1.6033, -0.96693, -0.0017109),
    4: (44.488, 0.23056, -0.31943, -0.34116, 1.1953, -0.64491, -0.0010429),
    5: (90.0, 0.24756, -0.10973, -0.078773, 0.90647, -1.5234, 1.1169),
    6: (-17.368, -0.14586, -0.21413, 1.1575, -3.0438, 3.7398, -1.9076),
    7: (-4.5588, -0.16518, 0.15273, -0.11745, 0.06441, -0.016762, 0.0013438),
    8: (-26.339, -0.13901, 0.060831, -0.0053724, -0.001645, 0.0004046, -2.6221e-05),
    9: (-12.803, -0.073089, 0.02425, -0.0050588, 0.00041274, 2.1219e-05, -3.6358e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.239, None),  # 1
    (1.348, 0.786, 1.54),
    (68.37, 0.055, None),
    (-6.094, 0.221, 1.66),
    (25.381, 0.427, None),  # 5
    (-2.634, 1.169, 1.54),
    (-1.042, 0.363, None),
    (-2.945, 0.3, 1.54),
    (1.648, 0.168, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.62, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11333848B2/example-2")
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
