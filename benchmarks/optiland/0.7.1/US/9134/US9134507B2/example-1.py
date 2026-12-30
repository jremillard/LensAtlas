"""Camera lens, 7 elements, 18.32 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (7.01177, 0.000170754, -3.4194e-07, 1.25705e-07, -2.19437e-09),
    13: (-2.16285, 0.000126506, 3.79544e-06, 8.67908e-08, -3.66733e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-35.692, 0.8, 1.58313),  # 1
    (20.888, 1.33, None),
    (-20.058, 0.8, 1.71736),
    (-68.248, 0.2, None),
    (17.593, 0.8, 1.76182),  # 5
    (9.64, 2.44, 1.83481),
    (-22.161, 1.52, None),
    (INF, 1.0, None),
    (14.09, 3.1, 1.83481),
    (-9.782, 0.81, 1.6727),  # 10
    (12.779, 2.26, None),
    (-10.864, 1.2, 1.8061),
    (-12.678, 11.73, None),
    (INF, 1.4, 1.5168),
    (INF, 0.499562, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9134507B2/example-1")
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
