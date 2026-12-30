"""Reproduction lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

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
    3: (0.416103, 1.45873e-06, -9.3184e-09, -5.30585e-11, 9.98433e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.214, 7.314, 1.816),  # 1
    (98.753, 2.586, 1.84666),
    (36.199, 0.278, None),
    (14.491, 2.409, 1.84666),
    (10.364, 10.175, None),  # 5
    (-8.428, 1.928, 1.84666),
    (-10.707, 0.28, None),
    (-91.808, 2.158, 1.84666),
    (138.815, 5.495, 1.816),
    (-20.512, 28.203, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.135419, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-4")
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
