"""Miniature camera lens, 7 elements, 4.8341 mm, f/1.750. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0815, 0.0055, 0.0014, -0.0029, 0.0061, -0.0051, 0.002, -0.0003, 0.0, 0.0),
    2: (25.622, -0.0509, 0.133, -0.2101, 0.1935, -0.1078, 0.0334, -0.0045, 0.0, 0.0),
    3: (-1.7225, -0.0688, 0.1585, -0.2156, 0.1892, -0.1009, 0.0303, -0.004, 0.0, 0.0),
    4: (0.011, -0.0397, 0.0365, 0.0313, -0.0936, 0.1109, -0.0595, 0.0137, 0.0, 0.0),
    5: (0.49, -0.0743, 0.0501, -0.0466, 0.0606, -0.0386, 0.013, -0.0015, 0.0, 0.0),
    6: (7.0482, -0.0885, 0.0384, -0.0259, 0.0308, -0.0159, 0.0036, -0.0003, 0.0, 0.0),
    7: (21.918, -0.0229, 0.0042, -0.0033, 0.0044, -0.0002, -0.0006, 0.0001, 0.0, 0.0),
    8: (25.736, -0.0244, 0.007, -0.0107, 0.0065, -0.0016, 0.0002, -7e-06, 0.0, 0.0),
    9: (1.6857, -0.0527, 0.078, -0.0871, 0.0455, -0.0137, 0.0025, -0.0002, 0.0, 0.0),
    10: (76.281, -0.0552, 0.0643, -0.0583, 0.0243, -0.005, 0.0005, -2e-05, 0.0, 0.0),
    11: (-52.836, 0.0115, -0.0347, 0.0203, -0.0087, 0.0021, -0.0002, 1e-05, 0.0, 0.0),
    12: (0.0, -0.0339, -0.0007, 0.0021, -0.0008, 8e-05, 1e-05, -4e-06, 3e-07, -9e-09),
    13: (-0.9427, -0.1816, 0.0377, -0.0008, -0.001, 0.0002, -2e-05, 9e-07, -2e-08, 0.0),
    14: (-1.0048, -0.1579, 0.0494, -0.0121, 0.0022, -0.0003, 2e-05, -8e-07, 1e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.8494, 0.637, 1.547),  # 1
    (7.5507, 0.025, None),
    (2.5063, 0.24, 1.66),
    (1.7762, 0.4546, None),
    (4.0806, 0.13, 1.66),  # 5
    (3.9645, 0.2866, None),
    (12.4947, 0.7725, 1.547),
    (-21.8846, 0.4726, None),
    (-10.1915, 0.2163, 1.65),
    (-23.7853, 0.0943, None),  # 10
    (6.4332, 0.7822, 1.65),
    (6.049, 0.2542, None),
    (2.2224, 0.6031, 1.537),
    (1.6113, 0.25, None),
    (INF, 0.11, None),  # 15
    (INF, 0.5075, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11644647B2/table-43")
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
