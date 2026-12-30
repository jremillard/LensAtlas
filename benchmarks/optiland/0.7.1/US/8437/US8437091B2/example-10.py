"""Wide-angle lens, 3 elements, 1.27 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.063  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.52736, -0.0174531, 0.000896687, -2.07961e-05, 0.0, 0.0),
    2: (-1.15811, -0.0865889, 0.000923932, 0.00115769, 0.0, 0.0),
    3: (-1.0, -0.000375158, 0.00970823, 0.00233549, -0.000856603, 8.20186e-05),
    4: (7.59335, 0.529215, 0.900953, -2.53915, 39.3047, 0.0),
    6: (-54.8167, 1.07346, -4.03356, 25.1012, -65.7883, 0.0),
    7: (-1.22, 0.00252, 0.172, 0.678, 1.98, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.5071, 2.145, 1.535),  # 1
    (0.6937, 0.393, None),
    (1.6448, 1.952, 1.634),
    (1.42174, 0.425, None),
    (INF, -0.031, None),  # 5
    (2.02401, 0.815, 1.544),
    (-0.7574, 0.5, None),
    (INF, 0.7, 1.517),
    (INF, 0.795, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8437091B2/example-10")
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
