"""Camera lens, 5 elements, 16.5762 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.009, -0.0005525, -8.772e-06, -1.071e-07, -4.434e-09, -3.056e-11),
    2: (0.329, -0.0006123, -1.503e-05, -1.105e-07, -1.837e-08, 3.377e-10),
    9: (8.133, -0.000536, -1.696e-05, 1.177e-06, -8.28e-08, 1.378e-09),
    10: (20.075, -0.0007785, -9.9e-06, 5.759e-07, -2.632e-08, 5.456e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.5151, 2.0, 1.59),  # 1
    (6.7016, 1.4674, None),
    (INF, 6.814, None),
    (38.6, 3.9, 1.62),
    (-13.897, 0.1, None),  # 5
    (9.53, 3.27, 1.62),
    (-57.64, 3.6, 1.73),
    (7.2, 2.6144, None),
    (47.3541, 4.49, 1.68),
    (37.8246, 1.0, None),  # 10
    (INF, 1.05, 1.52),
    (INF, 1.2548, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12105262B2/table-11")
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
