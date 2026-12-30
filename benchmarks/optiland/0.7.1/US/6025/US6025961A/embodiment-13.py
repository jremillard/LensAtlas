"""Zoom lens for a digital camera, 6 elements, 7.2 to 20.9 mm, f/3.79 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (22.976, 3.0, 8.6618),
    2: (9.797, 7.918, 8.6621),
    3: (2.056, 16.289, 8.6547),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -3.3852e-05, -7.8693e-06, 6.5401e-07, -1.4836e-08, 5.6198e-11),
    6: (0.0, -0.00017967, -1.3292e-05, 1.0738e-06, -3.4418e-08, 3.4191e-10),
    10: (0.0, -0.00048194, 6.8718e-06, -2.437e-07, -4.9237e-10, -8.8829e-13),
    11: (0.0, 0.00011119, 1.5629e-05, 1.0481e-07, 3.8919e-11, -5.0038e-13),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (13.848, 1.001, 1.781),  # 1
        (8.22, 3.36, None),
        (24.413, 1.001, 1.7725),
        (8.035, 1.96, None),
        (17.206, 2.59, 1.84506),  # 5
        (50.391, d6, None),
        (INF, 1.5, None),
        (6.714, 3.151, 1.48749),
        (-90.945, 2.171, None),
        (-38.413, 2.021, 1.84506),  # 10
        (33.049, 1.061, None),
        (65.472, 2.201, 1.51823),
        (-16.002, d13, None),
        (INF, 4.0, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-13")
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
