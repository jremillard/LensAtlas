"""Camera lens, 5 elements, 5.53 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    10: (0.0, -0.000392559, -0.000101625, 2.3857e-05, -3.02537e-06, 2.0036e-07, -5.27476e-09),
    11: (0.0, 0.000533338, -7.25276e-06, 8.72524e-07, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-13.833, 0.75, 1.60562),  # 1
    (5.555, 1.05, None),
    (9.028, 2.02, 2.1042),
    (139.933, 1.0, None),
    (INF, 0.8, None),  # 5
    (-5.078, 0.9, 1.92286),
    (34.127, 0.3, None),
    (30.853, 2.08, 1.7725),
    (-6.452, 0.16, None),
    (7.42, 2.33, 1.55332),  # 10
    (-9.581, 7.79, None),
    (INF, 0.7, 1.51633),
    (INF, 0.500381, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10866387B2/example-7")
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
