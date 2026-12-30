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
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.9371, -0.014317, -0.0013226, -0.002364, 0.0),
    4: (0.0, -0.0023264, 0.012597, -0.0018873, 0.0),
    6: (-100.4964, 0.039089, -0.0085671, 0.0010117, 0.0),
    7: (-3.409, 0.00033244, 0.0018051, 4.5537e-06, 0.0),
    8: (-3.0523, -0.0075482, -0.0029533, 0.0006836, -3.5377e-05),
    9: (-2.5972, -0.013548, 3.9581e-05, 8.7152e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (3.8968, 0.9226, 1.52542),
    (-3.9948, 0.2, None),
    (43.0601, 0.6, 1.58423),
    (2.6728, 0.6191, None),  # 5
    (-5.8315, 1.0602, 1.52542),
    (-2.6881, 0.2, None),
    (1.583, 0.8481, 1.52542),
    (1.331, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.2, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-6-lens-table-18")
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
