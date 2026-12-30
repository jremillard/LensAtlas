"""Camera lens, 6 elements, 35.35 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    13: (0.0, -6.259e-05, 2.309e-05, -2.831e-07, 8.669e-09, -5.575e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.78, 2.82, 1.804),  # 1
    (-146.33, 0.64, None),
    (-35.68, 1.56, 1.62588),
    (22.68, 2.08, None),
    (-27.0, 2.41, 1.7725),  # 5
    (-18.86, 1.77, None),
    (INF, 3.19, None),
    (24.62, 2.23, 1.834),
    (-51.93, 1.1, None),
    (-24.35, 1.46, 1.72825),  # 10
    (30.29, 2.01, None),
    (-18.02, 3.01, 1.7725),
    (-12.85, 25.805364, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830474A/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
