"""Projection lens, 6 elements, 16.557 mm, f/1.440. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 4.67946e-05, -6.31374e-07, 3.68872e-09, -3.04954e-12, -8.57749e-14, 4.32472e-16, -6.2864e-19),
    3: (-0.414478, 1.92928e-05, -4.48132e-07, -8.94763e-09, 2.12877e-10, -2.05908e-12, 9.32012e-15, -1.58058e-17),
    13: (0.0, -1.73053e-05, 6.71173e-08, -1.46541e-09, 1.50715e-11, -1.19267e-13, 4.73305e-16, -7.88595e-19),
    14: (0.0, -6.84077e-06, 1.86294e-07, -2.6411e-09, 1.8659e-11, -9.57962e-14, 2.78992e-16, -3.76813e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (-70.5, 2.0, 1.5251),
    (12.1, 11.23631, None),
    (INF, 6.77, None),
    (59.87, 5.301, 1.7859),  # 5
    (-40.02, 19.69332, None),
    (INF, 3.528, None),
    (500.0, 6.784, 1.4875),
    (-16.73, 2.0, 1.8467),
    (-187.81, 8.953, None),  # 10
    (76.26, 8.5, 1.5163),
    (-27.94, 0.1, None),
    (75.72, 4.655, 1.5251),
    (-52.99, 5.0, None),
    (INF, 0.00019, None),  # 15
    (INF, 24.5, 1.5168),
    (INF, 5.84318, None),
    (INF, -0.03, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12298596B2/example-7")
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
