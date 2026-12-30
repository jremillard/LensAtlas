"""Camera lens, 7 elements, 23.42 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.0871e-05, -4.27926e-07, -1.04734e-08, -1.48266e-10),
    13: (0.0, 0.000188752, 9.04904e-07, 8.62046e-08, -1.22399e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.393, 2.12, 1.8208),  # 1
    (14.35, 0.7, 1.69895),
    (7.44, 1.92, None),
    (-29.751, 0.7, 1.64769),
    (22.787, 0.1, None),  # 5
    (14.677, 2.29, 1.883),
    (-191.434, 1.2, None),
    (INF, 1.2, None),
    (17.856, 2.86, 1.881),
    (-8.223, 0.6, 1.6727),  # 10
    (21.102, 1.3, None),
    (-18.0, 1.0, 1.88202),
    (-22.111, 13.94, None),
    (INF, 1.4, 1.51633),
    (INF, 0.700312, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12366721B2/example-7")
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
