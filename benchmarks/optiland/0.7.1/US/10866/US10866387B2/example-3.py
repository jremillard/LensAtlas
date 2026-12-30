"""Camera lens, 5 elements, 5.52 mm, f/1.6. Optiland 0.7.1.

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
    9: (0.0, -0.000574796, -5.59976e-05, 1.60354e-05, -2.4013e-06, 1.7611e-07, -5.01568e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-13.864, 0.75, 1.603),  # 1
    (5.154, 0.72, None),
    (7.419, 1.64, 2.00275),
    (130.251, 0.4, None),
    (INF, 0.8, None),  # 5
    (-5.006, 1.26, 1.84666),
    (6.332, 2.85, 1.734),
    (-6.332, 0.15, None),
    (7.731, 2.35, 1.59201),
    (-10.281, 7.756, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.499527, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10866387B2/example-3")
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
