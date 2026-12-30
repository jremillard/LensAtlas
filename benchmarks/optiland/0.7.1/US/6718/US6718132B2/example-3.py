"""Zoom lens, 16 elements, 5.919 to 33.448 mm, f/2.89 to 3.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d11, d15, d23, d26
    1: (1.383, 13.898, 6.684, 2.501, 2.327),
    2: (7.918, 7.363, 2.189, 7.08, 2.244),
    3: (14.291, 0.99, 1.01, 8.758, 1.745),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000206128, -9.12096e-07, -4.30561e-08, 1.09813e-09),
    13: (-3.9895, 0.000189732, -6.50497e-06, 5.10027e-07, -1.95031e-08),
    16: (-0.64394, 8.51623e-05, 1.80838e-06, -2.98161e-08, 2.28622e-09),
    19: (-28.4866, -0.000101774, -1.04454e-05, 1.60236e-07, -3.04227e-09),
    24: (-0.03639, 7.11396e-05, 7.22409e-06, -4.57801e-07, 1.20054e-08),
}  # fmt: skip


def rows(d5, d11, d15, d23, d26):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (26.775, 1.2, 1.84666),  # 1
        (17.574, 3.074, 1.48749),
        (185.582, 0.1, None),
        (25.927, 2.08, 1.72916),
        (229.083, d5, None),  # 5
        (-31.934, 0.04, 1.5194),
        (-45.433, 0.8, 1.8061),
        (7.198, 2.003, None),
        (-12.589, 0.8, 1.48749),
        (10.383, 1.818, 1.84666),  # 10
        (-129.968, d11, None),
        (INF, 1.0, None),
        (12.124, 0.04, 1.5194),
        (12.016, 1.264, 1.48749),
        (33.618, d15, None),  # 15
        (8.25, 0.04, 1.5194),
        (8.301, 2.73, 1.48749),
        (-51.352, 0.388, None),
        (22.209, 1.771, 1.58313),
        (-18.512, 0.1, None),  # 20
        (121.29, 2.306, 1.7725),
        (-12.334, 0.8, 1.71736),
        (5.53, d23, None),
        (9.624, 0.04, 1.5194),
        (9.255, 2.595, 1.51823),  # 25
        (-68.652, d26, None),
        (INF, 0.927, 1.54892),
        (INF, 0.8, None),
        (INF, 0.5, 1.5),
        (INF, 0.99, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6718132B2/example-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
