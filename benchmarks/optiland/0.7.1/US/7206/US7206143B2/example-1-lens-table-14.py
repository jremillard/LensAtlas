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
    4: (0.0, -0.034699, -0.023969, 0.017809, -0.0033719),
    5: (0.0, -0.0027059, -0.016898, -0.0022033, 0.0),
    6: (-1.2818, 0.12482, -0.024728, -0.0041675, 0.0),
    7: (-1.6988, 0.021086, 0.0050063, -0.00017055, 0.00017757),
    8: (-3.5321, -0.0023378, -0.0044544, 0.00051437, 0.0),
    9: (-3.6929, -0.0084357, -0.0017976, 0.00017871, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (3.4988, 0.8016, 1.60311),
    (-16.9666, 0.2646, None),
    (-89.0994, 0.6, 1.58423),
    (3.8874, 0.4089, None),  # 5
    (-2.8033, 0.866, 1.52542),
    (-1.7454, 0.2, None),
    (1.7817, 0.8089, 1.52542),
    (1.5291, 2.0, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.2, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-1-lens-table-14")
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
