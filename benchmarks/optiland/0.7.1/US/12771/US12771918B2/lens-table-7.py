"""Camera lens, 9 elements, 9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-6.31, 0.000228, -3.5e-05, 1e-06, -7.35e-09, 2.71e-11),
    2: (-0.352, -0.00192, -4.7e-05, 5e-06, -2.24e-07, 4.12e-09),
    3: (0.0, 0.000771, -3.3e-05, 0.0, 0.0, 0.0),
    4: (0.0, 0.000419, -5e-05, 0.0, 0.0, 0.0),
    7: (0.0, -0.000149, 1e-06, 0.0, 0.0, 0.0),
    8: (0.0, -4.9e-05, 3e-06, 0.0, 0.0, 0.0),
    12: (0.0, -0.000154, 1e-06, 0.0, 0.0, 0.0),
    13: (0.0, 0.000184, 4e-06, 0.0, 0.0, 0.0),
    17: (0.0, 6e-06, 1.2e-05, -1e-06, 1.48e-08, -1.14e-10),
    18: (0.0, -0.00359, 0.000192, -6e-06, 1.06e-07, -7.51e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.346, 4.209, 1.731),  # 1
    (4.861, 1.746, None),
    (-1402.316, 1.161, 1.537),
    (12.245, 1.525, None),
    (-9.699, 4.242, 1.816),  # 5
    (-11.228, 0.4, None),
    (9.632, 1.948, 1.537),
    (111.319, 4.569, None),
    (INF, 0.2, None),
    (14.138, 3.25, 1.595),  # 10
    (-12.512, 0.2, None),
    (-15.633, 1.54, 1.537),
    (33.321, 0.2, None),
    (13.182, 3.879, 1.603),
    (-7.598, 2.779, 1.762),  # 15
    (30.2, 1.236, None),
    (13.783, 4.5, 1.589),
    (-116.364, 1.203, None),
    (INF, 0.58, 1.517),
    (INF, 0.15, None),  # 20
    (INF, 0.5, 1.517),
    (INF, 0.54, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12771918B2/lens-table-7")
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
