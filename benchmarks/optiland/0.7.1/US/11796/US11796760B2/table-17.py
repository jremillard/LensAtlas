"""Camera lens, 7 elements, 14.2 mm, f/2.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    5: (-0.60618, 0.00083, 5e-05, 0.0, 0.0, 0.0, 0.0),
    6: (-1.21584, 0.00163, -1e-05, 0.0, 0.0, 0.0, 0.0),
    7: (-99.0, -0.00274, 0.00053, 0.0, 0.0, 0.0, 0.0),
    8: (0.28176, -0.00563, 0.00041, -3e-05, 1e-05, 0.0, 0.0),
    9: (0.46564, -0.00452, 0.00079, -2e-05, 0.0, 0.0, 0.0),
    10: (22.60935, -0.00675, 0.00135, 1e-05, 6e-05, 1e-05, -1e-05),
    11: (96.09024, -0.00523, 0.00017, 0.0004, -1e-05, 1e-05, -1e-05),
    12: (0.3052, -0.00799, 0.00253, 0.00079, 0.00024, -0.00014, 0.0),
    13: (-1.50913, -0.01552, 0.00268, 0.00176, 0.0, 1e-05, 0.0),
    14: (-53.32311, -0.00524, 0.00136, 0.00011, 0.00034, 2e-05, -2e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, 2.2, 1.723),
    (INF, 2.2, 1.723),
    (INF, 1.65, None),
    (3.57, 1.764, 1.537),  # 5
    (-10.41, 0.109, None),
    (-49.07, 0.662, 1.646),
    (2.94, 1.053, None),
    (3.42, 0.775, 1.679),
    (73.66, 0.188, None),  # 10
    (43.58, 0.869, 1.646),
    (2.96, 0.704, None),
    (6.34, 0.416, 1.537),
    (10.77, 2.001, None),
    (INF, 0.21, 1.519),  # 15
    (INF, 4.345, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11796760B2/table-17")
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
