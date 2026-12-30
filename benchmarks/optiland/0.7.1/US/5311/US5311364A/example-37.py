"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.001976, -1.44894e-07, 8.37117e-10, 1.18126e-12, -2.81943e-14),
    7: (0.003234, 1.98394e-06, -1.151368e-08, 8.59008e-11, 2.19876e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.062, 7.058, 1.816),  # 1
    (101.762, 2.194, 1.84666),
    (34.772, 0.281, None),
    (13.4, 2.341, 1.84666),
    (9.926, 10.026, None),  # 5
    (-8.676, 1.907, 1.84666),
    (-11.101, 0.374, None),
    (-86.769, 2.236, 1.84666),
    (174.517, 5.598, 1.816),
    (-20.444, 27.579, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.082006, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-37")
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
