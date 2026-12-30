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
    3: (0.148534, 5.4488e-07, -4.46336e-09, -3.08116e-11, 4.6951e-13),
    8: (2.192532, -4.6166e-07, 3.37438e-09, 1.00874e-11, 2.93553e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.15, 7.072, 1.816),  # 1
    (115.568, 2.212, 1.84001),
    (35.289, 0.364, None),
    (13.519, 2.319, 1.847),
    (9.961, 10.091, None),  # 5
    (-8.904, 1.92, 1.847),
    (-11.439, 0.324, None),
    (-87.428, 2.198, 1.83128),
    (123.148, 5.524, 1.81963),
    (-20.584, 28.715, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-68")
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
