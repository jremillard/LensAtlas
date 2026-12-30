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
    3: (0.046746, 1.51931e-07, 1.68787e-09, 6.75386e-11, 3.7855e-13),
    5: (0.015008, 3.96724e-06, 2.9425e-08, -3.50047e-10, -5.23492e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.079, 7.275, 1.816),  # 1
    (112.387, 2.474, 1.83356),
    (35.756, 0.426, None),
    (14.85, 2.413, 1.847),
    (10.566, 10.013, None),  # 5
    (-8.57, 1.901, 1.847),
    (-10.905, 0.398, None),
    (-88.369, 2.127, 1.82319),
    (111.874, 5.451, 1.81802),
    (-20.584, 27.205, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.03209, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-48")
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
