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
    6: (0.007559, -9.41485e-06, -1.34254e-08, -1.63958e-09, 1.76908e-11),
    10: (-0.007788, 3.42452e-07, -1.45934e-09, 2.07325e-11, 4.2803e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.344, 7.026, 1.816),  # 1
    (125.931, 2.175, 1.83789),
    (36.003, 0.1, None),
    (13.278, 2.442, 1.847),
    (9.806, 10.121, None),  # 5
    (-9.753, 2.055, 1.847),
    (-12.973, 0.329, None),
    (-86.779, 2.449, 1.81669),
    (123.55, 5.732, 1.82082),
    (-20.25, 27.653, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.133307, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-90")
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
