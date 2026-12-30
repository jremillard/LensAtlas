"""Camera lens, 6 elements, 16.06 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.8  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.7283, -7.9324e-05, -2.2682e-07, 1.3575e-09, -2.8901e-11, 1.8624e-13),
    2: (1.1454, -8.6828e-05, -7.5943e-08, 5.6449e-09, -8.44e-11, 6.5528e-13),
    7: (-1.3587, -2.7444e-05, -7.4029e-08, -9.5866e-10, 9.3217e-12, -6.9403e-14),
    8: (0.5546, 1.8019e-05, -1.1792e-07, 2.4916e-10, -1.7044e-12, -2.1114e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (38.9373, 4.0043, 1.66),  # 1
    (26.3933, 3.5457, None),
    (INF, 1.0, None),
    (-34.34, 6.3057, 1.63),
    (24.9839, 5.9481, 1.64),  # 5
    (-24.9839, 0.1, None),
    (22.0182, 8.3801, 1.53),
    (-24.5845, 0.1, None),
    (10.2581, 5.0007, 1.72),
    (39.2369, 1.0, 1.79),  # 10
    (6.9667, 3.0, None),
    (INF, 0.95, 1.52),
    (INF, 5.0019, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12007624B2/table-13")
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
