"""Wide-angle lens, 5 elements, 5.05 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.59, -0.002582, -0.0001899, -2.499e-06, 1.096e-06, -4.849e-08, 6.916e-10),
    2: (-0.72, -0.008786, -0.001544, 0.0001963, -1.012e-05, 2.931e-08, -4.138e-12),
    10: (0.0, -0.00288, -9.555e-05, 1.485e-05, -4.222e-06, 1.604e-16, 3.511e-19),
    11: (0.0, -0.00395, 0.0003398, -4.031e-05, 8.717e-07, 4.31e-16, -5.39e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.359, 2.423, 1.814),  # 1
    (1.879, 3.244, None),
    (12.43, 4.736, 1.702),
    (-6.954, 0.7, None),
    (INF, 0.1, None),  # 5
    (4.451, 3.15, 1.5),
    (-6.803, 0.25, None),
    (-5.983, 0.5, 1.823),
    (14.646, 0.566, None),
    (7.164, 2.062, 1.696),  # 10
    (INF, 2.241, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10809493B2/table-3")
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
