"""Miniature camera lens, 3 elements, 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (16.6569, -0.21175, 0.24986, -1.0799, 0.67759),
    3: (-3.0582, -0.20333, -0.010575, 0.036568, -0.07242),
    4: (0.0, 0.021456, -0.041265, 0.033083, -0.0035946),
    5: (-5.0261, 0.014181, 0.018308, -0.021621, 0.0074684),
    6: (0.0, -0.073992, 0.050526, -0.010842, -0.0005795),
    7: (-6.1449, -0.012884, -0.017773, 0.015345, -0.0031206),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-6.5436, 1.0517, 1.52542),
    (-0.7168, 0.1, None),
    (-30.012, 0.6, 1.58423),
    (0.7919, 0.5843, None),  # 5
    (3.999, 1.2677, 1.52542),
    (-2.9858, 0.5, None),
    (INF, 1.0, 1.51633),
    (INF, 0.3868, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-1")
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
