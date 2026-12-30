"""Eyepiece, 6 elements, 21.22 mm, f/3.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-24.30437, -3.937811e-06, 1.396362e-07, 6.271357e-11, -1.703654e-12),
    6: (-247994.8, -2.10953e-05, 7.343356e-08, 2.774891e-10, -1.528556e-12),
    7: (584.9283, 6.549401e-05, 1.442423e-07, -1.756133e-09, 2.392617e-12),
    8: (-2.859731, 0.000105771, 4.927167e-08, -1.481119e-09, 1.95097e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 10.0, None),  # 1
    (-74.88661, 1.182315, 1.80518),
    (-77.47562, 4.438144, 1.88067),
    (-24.25599, 0.1969599, None),
    (-71.73665, 1.340749, 1.8081),  # 5
    (-911.716, 0.198743, None),
    (494.8345, 1.242744, 1.8155),
    (-61.62204, 0.1995371, None),
    (28.47602, 17.35285, 1.88067),
    (-41.16908, 1.199999, 1.9525),  # 10
    (28.71935, 8.483998, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5926321A/table-5")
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
