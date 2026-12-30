"""Zoom lens, 21 elements, 25 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, 2.67e-06, 4.88e-10, -1.72e-12, 3.48e-15, -3.08e-18),
    18: (0.0, 7.37e-06, 9.58e-09, -2.91e-11, 5.44e-13, -2.08e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1310.28, 4.0, 1.741),  # 1
    (185.45, 15.42, 1.439),
    (-491.24, 0.15, None),
    (114.03, 22.92, 1.439),
    (-414.75, 0.15, None),  # 5
    (124.71, 15.28, 1.439),
    (-1081.75, 3.65, 1.72),
    (-463.2, 6.85, None),
    (-259.08, 4.0, 1.741),
    (259.49, 0.28, None),  # 10
    (681.32, 1.5, 1.883),
    (28.95, 3.0, None),
    (43.79, 7.99, 1.801),
    (-1833.05, 5.0, None),
    (-42.4, 3.0, 1.497),  # 15
    (27.21, 10.0, 1.573),
    (-129.47, 77.07, None),
    (56.27, 5.0, 1.532),
    (-184.94, 1.66, None),
    (-34.08, 1.0, 1.497),  # 20
    (20.23, 3.18, 1.573),
    (33.79, 60.98, None),
    (INF, 0.15, None),
    (49.87, 5.0, 1.618),
    (-193.54, 0.15, None),  # 25
    (46.71, 5.36, 1.497),
    (-51.25, 1.4, 1.573),
    (44.59, 40.0, None),
    (49.65, 6.65, 1.439),
    (-24.36, 1.6, 1.740999),  # 30
    (-215.43, 0.15, None),
    (18.44, 8.0, 1.497),
    (136.43, 3.0, 1.54),
    (14.45, 20.93, None),
    (51.73, 7.0, 1.564),  # 35
    (-44.51, 0.15, None),
    (INF, 30.0, 1.603),
    (INF, 16.2, 1.516),
    (INF, 0.15, None),  # 39
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9535237B2/example-3")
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
