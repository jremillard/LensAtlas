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
    8: (0.744343, -1.64e-07, 2.76977e-09, 8.73591e-12, -5.9384e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.076, 7.018, 1.816),  # 1
    (112.116, 2.123, 1.84493),
    (34.562, 0.374, None),
    (13.335, 2.33, 1.847),
    (9.908, 10.172, None),  # 5
    (-8.527, 1.869, 1.847),
    (-10.835, 0.401, None),
    (-86.142, 2.171, 1.84272),
    (139.558, 5.537, 1.81635),
    (-20.545, 27.719, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.027918, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-21")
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
