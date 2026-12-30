"""Camera lens, 5 elements, 7 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00023491, -1.4307e-05, 1.0341e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (28.8168, 1.0, 1.51633),  # 1
    (4.1347, 2.8584, None),
    (INF, 6.72, 1.8061),
    (INF, 1.0, None),
    (INF, 0.0, None),  # 5
    (15.9442, 2.4666, 1.6398),
    (-8.1751, 0.2, None),
    (8.0, 2.8402, 1.51633),
    (-7.0862, 2.5217, 1.80518),
    (5.4391, 1.7398, None),  # 10
    (22.0675, 2.5, 1.6968),
    (-7.1943, 3.2349, None),
    (INF, 4.53, 1.54771),
    (INF, 0.8, 1.5242),
    (INF, 1.000132, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5448319A/embodiment-3")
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
