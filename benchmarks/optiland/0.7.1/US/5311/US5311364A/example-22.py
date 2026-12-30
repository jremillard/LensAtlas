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
    10: (-0.054674, 2.25866e-06, -7.91677e-09, 4.66936e-11, -5.1697e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.015, 6.558, 1.816),  # 1
    (118.268, 2.062, 1.84666),
    (38.829, 0.1, None),
    (14.366, 2.903, 1.84666),
    (10.387, 10.657, None),  # 5
    (-9.296, 2.263, 1.84666),
    (-12.426, 0.1, None),
    (-106.453, 2.219, 1.84666),
    (143.133, 5.333, 1.816),
    (-20.496, 28.217, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.126189, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-22")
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
