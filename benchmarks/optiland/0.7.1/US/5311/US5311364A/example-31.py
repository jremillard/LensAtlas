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
    1: (-0.018862, -1.01049e-06, 1.91731e-09, -2.04957e-11, -8.56358e-14),
    5: (0.020362, 5.06392e-06, -3.294908e-08, 7.41789e-10, -6.613e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.149, 7.148, 1.816),  # 1
    (105.746, 3.149, 1.84666),
    (41.831, 0.1, None),
    (16.846, 2.744, 1.84666),
    (10.955, 10.002, None),  # 5
    (-8.682, 2.003, 1.84666),
    (-11.142, 0.1, None),
    (-103.393, 2.329, 1.84666),
    (133.142, 5.361, 1.816),
    (-20.671, 26.55, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.100069, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-31")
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
