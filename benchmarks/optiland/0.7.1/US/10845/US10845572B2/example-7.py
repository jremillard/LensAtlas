"""Camera lens, 6 elements, 15.7 mm, f/3.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.78  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000271502, 9.04308e-06, -6.14012e-07, 5.78048e-08, -2.15199e-09, 3.93607e-11),
    10: (0.0, 0.000577816, -3.98329e-06, 0.0, 0.0, 0.0, 0.0),
    11: (5.29089, 0.00101998, 1.03128e-05, -3.03249e-08, 1.61176e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.742, 0.7, 1.58313),  # 1
    (11.85, 2.46, None),
    (-12.492, 0.6, 1.5927),
    (9.512, 2.46, 1.83481),
    (-16.061, 1.1, None),  # 5
    (INF, 1.2, None),
    (10.604, 2.97, 1.83481),
    (-7.496, 0.5, 1.6727),
    (12.03, 1.43, None),
    (-14.261, 1.0, 1.9027),  # 10
    (-17.022, 10.301, None),
    (INF, 1.4, 1.51633),
    (INF, 0.699637, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10845572B2/example-7")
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
