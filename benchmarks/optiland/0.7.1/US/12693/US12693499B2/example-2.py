"""Camera lens, 8 elements, 3.847 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.026, 0.000193868, -1.20096e-05, 2.82312e-07, -3.50854e-09, 1.78853e-11),
    2: (-0.843, 0.0017151, 4.473e-05, 3.86236e-07, -7.34345e-09, 5.87715e-09),
    14: (-0.821, -0.00149667, 2.39402e-05, -4.58026e-06, 2.19582e-07, -2.57041e-09),
    15: (0.0, -0.000535677, -7.88816e-06, 1.7152e-07, 1.98839e-08, 8.46998e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (21.392, 1.122, 1.768),  # 1
    (3.993, 5.262, None),
    (-8.71, 3.273, 1.55),
    (-17.131, 0.25, None),
    (17.734, 1.895, 1.911),  # 5
    (-41.865, 1.15, None),
    (INF, 1.503, None),
    (11.912, 1.712, 1.569),
    (-22.557, 0.069, None),
    (9.925, 2.505, 1.593),  # 10
    (-10.028, 0.005, 1.517),
    (-10.028, 0.54, 1.87),
    (23.038, 2.318, None),
    (10.183, 2.87, 1.619),
    (57.541, 0.798, None),  # 15
    (INF, 0.3, 1.517),
    (INF, 2.45, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12693499B2/example-2")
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
