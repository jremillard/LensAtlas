"""Two-lens aspheric bar code reader lens, 18 mm, f/6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.9  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.4052, 0.00025966, 2.7546e-05, -1.2619e-06, 4.2774e-07),
    2: (3.2397, -0.00014917, -5.7793e-05, 1.6407e-05, -9.1923e-06),
    4: (3.2397, 0.00014917, 5.7793e-05, -1.6407e-05, 9.1923e-06),
    5: (0.4052, -0.00025966, -2.7546e-05, 1.2619e-06, -4.2774e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.0771, 3.0, 1.7254),  # 1
    (5.2044, 0.6, None),
    (INF, 0.6, None),
    (-5.2044, 3.0, 1.7254),
    (-5.0771, 25.798, None),  # 5
    (INF, 0.8, 1.505),
    (INF, 0.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5166830A/example-1")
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
out["f1"] = focal_length(lens)
print(json.dumps(out))
