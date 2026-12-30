"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (13.4593, -0.011668, -0.028971, 0.017719),
    5: (0.0, 0.035029, -0.037895, -0.020912),
    6: (0.0, 0.15738, -0.04564, -0.016164),
    7: (-1.1579, 0.010562, 0.0097077, 0.001116),
    8: (-5.0422, -0.021966, -0.008169, 0.0011173),
    9: (-3.7633, -0.037055, 0.0012836, -8.2364e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.8466, 0.7629, 1.6516),  # 1
    (-18.1171, 0.1, None),
    (INF, 0.4494, None),
    (-4.3919, 0.6, 1.58423),
    (12.6091, 0.213, None),  # 5
    (-3.6435, 0.8891, 1.52542),
    (-1.8034, 0.2, None),
    (1.9373, 0.8025, 1.52542),
    (1.6919, 1.9536, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.3184, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-5-lens-table-13")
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
