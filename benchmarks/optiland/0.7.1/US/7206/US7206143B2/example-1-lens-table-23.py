"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (8.987, -0.027536, 0.0426, -0.028061, 0.013592),
    5: (-83.8153, 0.039328, -0.039784, 0.0071802, 0.0),
    6: (7.4795, 0.12216, -0.062283, 0.010173, 0.0),
    7: (-2.4784, 0.031637, -0.010931, 0.0027926, 0.00051589),
    8: (-2.1822, -0.035837, -0.0015145, 0.0014274, -0.00010646),
    9: (-3.394, -0.029231, 0.0026368, -0.00030961, 3.1131e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (2.9186, 0.8621, 1.60311),
    (-12.7072, 0.3557, None),
    (-4.2153, 0.6, 1.57268),
    (5.7138, 0.2967, None),  # 5
    (-6.1337, 0.8514, 1.50913),
    (-2.1486, 0.2, None),
    (1.99, 0.9374, 1.50913),
    (1.7071, 1.5351, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.3453, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-1-lens-table-23")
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
