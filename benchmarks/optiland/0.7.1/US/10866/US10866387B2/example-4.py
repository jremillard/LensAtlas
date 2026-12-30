"""Camera lens, 6 elements, 6.02 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    9: (0.0, -0.000369067, -6.12964e-05, 1.26636e-05, -1.44535e-06, 8.06838e-08, -1.75019e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.673, 0.75, 1.51633),  # 1
    (6.551, 0.6, None),
    (8.016, 1.6, 1.95906),
    (44.256, 0.5, None),
    (INF, 0.8, None),  # 5
    (-6.111, 1.0, 1.84666),
    (6.966, 3.46, 1.7725),
    (-6.966, 0.15, None),
    (7.045, 2.98, 1.59201),
    (-9.753, 0.8, 1.6398),  # 10
    (-16.577, 7.43, None),
    (INF, 0.7, 1.51633),
    (INF, 0.499965, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10866387B2/example-4")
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
