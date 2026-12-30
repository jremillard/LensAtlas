"""Zoom lens, 10 elements, 8.2 to 80 mm, f/1.84 to 2.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d10, d11, d17, d19, d21
    1: (1.0, 10.691, 7.287, 3.482, 6.214, 1.989598),
    2: (18.19, 4.698, 4.0, 3.863, 9.119, 1.991066),
    3: (28.9, 1.0, 2.0, 13.982, 1.0, 1.989187),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 6.9288e-05, 5.6374e-07, 2.2489e-08, 6.0499e-10),
    12: (0.0, -0.00012378, -4.3198e-07, -1.4125e-08, -2.3172e-11),
    18: (0.0, -8.828e-05, -1.3019e-06, 8.0155e-08, -1.1914e-09),
}  # fmt: skip


def rows(d5, d10, d11, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (54.2119, 1.2, 1.84666),  # 1
        (31.4943, 4.8, 1.56873),
        (-688.771, 0.15, None),
        (30.1869, 3.4, 1.60311),
        (116.1649, d5, None),  # 5
        (116.1422, 1.0, 1.85026),
        (7.2333, 2.65, None),
        (-16.2486, 1.0, 1.48749),
        (7.7276, 2.8, 1.84666),
        (46.5144, d10, None),  # 10
        (INF, d11, None),
        (9.4559, 4.4, 1.6779),
        (-103.5192, 0.15, None),
        (12.2391, 2.8, 1.60311),
        (86.5864, 0.14, None),  # 15
        (121.8855, 0.9, 1.84666),
        (6.3995, d17, None),
        (11.0973, 3.4, 1.6779),
        (-96.437, d19, None),
        (INF, 5.55, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5570233A/embodiment-4")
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
