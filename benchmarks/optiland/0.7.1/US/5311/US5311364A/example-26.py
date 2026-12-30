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
    1: (-0.020553, -1.11466e-06, 3.22682e-09, -1.15008e-11, -3.70485e-13),
    3: (0.452788, 1.16338e-06, -1.80592e-08, -2.71303e-10, 3.66208e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.82, 6.604, 1.72916),  # 1
    (110.237, 3.482, 1.78472),
    (44.391, 0.1, None),
    (15.208, 3.102, 1.84666),
    (10.405, 9.75, None),  # 5
    (-8.494, 2.539, 1.74077),
    (-11.316, 0.1, None),
    (-121.248, 1.0, 1.68893),
    (64.404, 5.547, 1.72916),
    (-20.306, 26.487, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.02814, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-26")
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
