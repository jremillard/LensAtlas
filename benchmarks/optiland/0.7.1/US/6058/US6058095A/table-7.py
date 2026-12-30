"""Disc objective of two lenses, NA 0.87, 1.724 mm, table 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 1
EPD = 0.086  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.197701, -0.00651357, -0.00160952, -0.000178084, -0.000123607, 5.6074e-05, -1.53752e-05),
    2: (-2844.414929, 0.00214002, -0.00060461, 0.000185228, -2.15933e-05, 0.00012064, -1.08143e-05),
    3: (-0.111875, 0.00734171, -0.00012069, 0.0156026, -0.0300969, 0.0003673, -0.00297252),
    4: (-963.993459, -0.0255448, -0.203457, -1.90844, 57.3442, -4.7731e-15, -1.61324e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.90713, 1.572909, 1.494122),  # 1
    (-56.67697, 0.536935, None),
    (1.11205, 1.351409, 1.587007),
    (-9.43955, 0.1, None),
    (INF, 0.1, 1.533),  # 5
    (INF, 0.0, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6058095A/table-7")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f1"] = focal_length(build(ROWS[0:2], first=1))
out["image_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
