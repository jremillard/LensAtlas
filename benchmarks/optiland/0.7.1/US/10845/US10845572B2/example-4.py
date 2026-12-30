"""Camera lens, 6 elements, 18.29 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.91  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000267419, 1.46337e-05, -1.15262e-06, 8.30471e-08, -2.7044e-09, 3.79775e-11),
    11: (1.42113, 0.000287593, 4.81917e-06, 4.83416e-08, 6.12592e-10, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (28.932, 0.8, 1.51633),  # 1
    (14.947, 1.79, None),
    (-20.736, 0.6, 1.6398),
    (7.987, 2.82, 1.883),
    (-24.675, 0.9, None),  # 5
    (INF, 1.1, None),
    (14.854, 2.72, 1.883),
    (-8.223, 0.6, 1.68893),
    (12.851, 1.55, None),
    (-13.712, 1.1, 1.88202),  # 10
    (-14.38, 12.452, None),
    (INF, 1.4, 1.51633),
    (INF, 0.699812, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10845572B2/example-4")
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
