"""Camera lens, 5 elements, 4.1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-10.6, 0.0, 0.0613, 0.0, -0.0807, 0.0, 0.0618, 0.0, -0.0332, 0.0, 0.0),
    2: (-10.0, 0.0, -0.038, 0.0, 0.0957, 0.0, -0.131, 0.0, 0.045, 0.0, 0.0),
    4: (10.0, 0.0, -0.0237, 0.0, 0.0615, 0.0, -0.0903, 0.0, -0.00512, 0.0, 0.0),
    5: (9.3, 0.0, -0.19, 0.0, 0.167, 0.0, -0.0984, 0.0, 0.00736, 0.0, 0.0),
    6: (0.195, 0.0, -0.156, 0.0, 0.0837, 0.0, 0.114, 0.0, -0.0838, 0.0, 0.0),
    7: (1.35, 0.0278, -0.0789, -0.00899, -0.000835, 0.0142, 0.0512, 0.0266, -0.0555, 0.0, 0.0),
    8: (1.42, 0.0159, 0.124, -0.0915, 0.00291, -0.00396, 0.0058, 0.0178, -0.0299, 0.0185, -0.00571),
    9: (-8.07, -0.133, 0.0598, 0.079, -0.0971, 0.0374, -0.0123, 0.00549, 0.00413, -0.00227, -0.000554),
    10: (-4.21, -0.144, 0.0202, 0.0197, -0.0411, 0.024, 0.00394, -0.00574, 0.00106, 0.0, 0.0),
    11: (-4.82, -0.00553, -0.0835, 0.0374, -0.00201, -0.000423, -0.000793, -0.000185, 0.000159, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.442, 0.517, 1.535),  # 1
    (-7.985, 0.04, None),
    (INF, 0.05, None),
    (36.736, 0.35, 1.535),
    (47.42, 0.04, None),  # 5
    (4.213, 0.3, 1.615),
    (2.003, 0.759, None),
    (-3.547, 0.696, 1.535),
    (-1.476, 0.111, None),
    (1.797, 0.55, 1.535),  # 10
    (0.976, 0.738, None),
    (INF, 0.15, 1.518),
    (INF, 0.7, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9001438B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
