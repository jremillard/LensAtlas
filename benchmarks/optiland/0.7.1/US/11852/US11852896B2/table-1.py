"""Telephoto lens, 7 elements, 19.05 mm, f/3.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.67026, 0.00027, 1e-05, 0.0, 0.0),
    5: (0.0, 0.00073, 0.0, 0.0, 0.0),
    6: (0.0, -0.00157, 0.00011, 0.0, 0.0),
    7: (0.0, -0.00364, 5e-05, -1e-05, 0.0),
    8: (0.0, -0.00294, 0.0002, -1e-05, 0.0),
    9: (0.0, -0.00287, 0.0003, -2e-05, 0.0),
    10: (0.0, -0.00301, -3e-05, 3e-05, -1e-05),
    11: (0.0, -0.00545, 0.00013, 5e-05, -1e-05),
    12: (0.0, -0.00328, 6e-05, 1e-05, 0.0),
    13: (0.0, -0.00153, -2e-05, 2e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 6.3, 1.723),  # 1
    (INF, 6.3, 1.723),
    (INF, 9.0, None),
    (5.23, 1.875, 1.537),
    (-11.46, 0.15, None),  # 5
    (-22.38, 0.947, 1.621),
    (4.73, 0.875, None),
    (5.36, 0.948, 1.679),
    (21.0, 0.1, None),
    (8.92, 0.861, 1.621),  # 10
    (3.51, 2.494, None),
    (4.45, 1.0, 1.547),
    (5.87, 5.169, None),
    (INF, 0.21, 1.519),
    (INF, 3.818, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11852896B2/table-1")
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
