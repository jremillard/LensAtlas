"""Camera lens, 6 elements, 2.1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 8.3853e-17, -7.5355e-12, 5.5724e-06),
    2: (0.0, -5.1615e-09, -1.5982e-11, -1.9701e-05),
    6: (0.0, -0.015704, -0.0035102, -0.012939),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.6663, 0.8, 1.5254),  # 1
    (2.7723, 6.0, None),
    (3.0653, 1.0, 1.58423),
    (7.2363, 1.5, None),
    (INF, 1.37, None),  # 5
    (3884.1391, 0.7, 1.68893),
    (1.8, 1.5, 1.6935),
    (-2.5864, 0.5, None),
    (INF, 0.8, 1.51633),
    (INF, 0.5, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.194432, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6775074B2/example-1")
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
