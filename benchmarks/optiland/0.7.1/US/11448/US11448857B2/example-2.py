"""Wide-angle lens, 7 elements, 2.26 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (94.32793, -0.00277, 0.000518, -0.00021, 3.6e-05),
    6: (6.676489, 0.000536, 0.000343, -6.72e-05, 1.84e-05),
    13: (-1.34768, -0.00615, 0.000573, -9.07e-05, 6e-06),
    14: (-14.2459, -0.00876, 0.000907, -8.55e-05, 2.68e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.0, 0.7, 1.7725),  # 1
    (3.3, 2.0693, None),
    (22.5039, 0.5, 1.5891),
    (2.234, 1.4852, None),
    (-27.6196, 1.8, 1.5311),  # 5
    (-14.093, 0.1, None),
    (7.3398, 2.2, 1.5174),
    (-3.815, 0.0, None),
    (INF, 1.7642, None),
    (5.0089, 2.6, 1.5891),  # 10
    (-3.0, 0.48, 1.8051),
    (5.7104, 0.1474, None),
    (4.4845, 2.739, 1.5311),
    (-5.8624, 1.4043, None),
    (INF, 0.8, 1.5167),  # 15
    (INF, 0.8728, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11448857B2/example-2")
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
