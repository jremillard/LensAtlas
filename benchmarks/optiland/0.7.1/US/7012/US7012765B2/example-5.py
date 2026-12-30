"""Camera lens, 4 elements, 4.62 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (30.941, -0.042034, -0.0113374, -0.0190511, 0.0, 0.0),
    2: (0.135971, -0.00478147, -0.000747998, -0.000983205, 0.0, 0.0),
    3: (-0.659894, 0.0438158, 0.00809796, 0.00533414, 0.0, 0.0),
    5: (-3.23815, -0.0504236, 0.0194768, -0.00478251, 0.000822955, -6.25846e-05),
    6: (-4.62711, -0.0156563, 0.00313815, -0.000928166, 0.000128099, -1.02368e-05),
    7: (-6.32956, -0.0109488, 0.000820999, -0.000102748, -4.96748e-06, 5.93535e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.561, 1.4, 1.525),  # 1
    (-1.704, 0.61, None),
    (-1.067, 0.7, 1.583),
    (-9.575, 1.42, 1.525),
    (-1.324, 0.15, None),  # 5
    (3.004, 0.75, 1.583),
    (1.608, 1.24, None),
    (INF, 0.3, 1.51633),
    (INF, 0.2, None),
    (INF, 0.3, 1.51633),  # 10
    (INF, 0.708558, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012765B2/example-5")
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
