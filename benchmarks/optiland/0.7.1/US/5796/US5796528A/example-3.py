"""Wide-angle lens for an image sensor, 5.15 mm, f/2.8, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00055278, -2.0032e-05, 2.1245e-06, -8.0626e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.4595, 2.3, 1.84666),  # 1
    (73.2856, 0.25, None),
    (8.3092, 0.75, 1.48749),
    (2.633, 3.762, None),
    (INF, 1.1, None),  # 5
    (-7.4826, 0.8, 1.84666),
    (10.0, 3.5, 1.72916),
    (-5.5677, 0.15, None),
    (10.1428, 3.6, 1.56384),
    (-8.6705, 1.5, None),  # 10
    (INF, 1.6, 1.51633),
    (INF, 2.02, 1.54771),
    (INF, 1.65, None),
    (INF, 0.75, 1.48749),
    (INF, 1.199893, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5796528A/example-3")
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
