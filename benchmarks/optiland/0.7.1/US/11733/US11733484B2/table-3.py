"""Miniature camera lens, 5 elements, 2.48 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-13.4317, 0.73471, -2.8013, 13.088, -87.236, 595.26, -3055.9, 9768.4, -17111.0, 12473.0),
    5: (1.071, -0.24227, 0.45343, -13.386, 128.01, -788.72, 2992.2, -6800.4, 8473.7, -4444.6),
    6: (93.3851, -0.56986, 0.83882, -10.233, 54.022, -141.7, 5.8494, 955.67, -2063.3, 1379.6),
    7: (-99.0, -0.35896, 1.1241, -7.0311, 31.642, -93.449, 180.79, -216.84, 150.14, -46.697),
    8: (-15.2741, -0.06913, 0.50136, -2.7685, 10.797, -25.124, 35.138, -29.302, 13.454, -2.6145),
    9: (-1.1731, 0.87083, -2.9139, 8.0966, -17.211, 26.623, -26.82, 16.287, -5.4056, 0.75411),
    10: (-37.8762, -0.23938, -0.01746, 0.3235, -0.35761, 0.2177, -0.08347, 0.019838, -0.00265, 0.000152),
    11: (-4.2677, -0.29596, 0.33368, -0.31027, 0.21794, -0.10908, 0.036864, -0.00786, 0.000944, -4.8e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2, 1.52),  # 1
    (INF, 0.4, None),
    (INF, -0.106, None),
    (1.2903, 0.4114, 1.55),
    (7.2395, 0.3117, None),  # 5
    (-7.18, 0.2752, 1.67),
    (6.8552, 0.1714, None),
    (-4.3742, 0.7176, 1.55),
    (-0.6255, 0.0824, None),
    (1.5554, 0.2744, 1.55),  # 10
    (0.4794, 0.3908, None),
    (INF, 0.3, 1.52),
    (INF, 0.4701, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11733484B2/table-3")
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
