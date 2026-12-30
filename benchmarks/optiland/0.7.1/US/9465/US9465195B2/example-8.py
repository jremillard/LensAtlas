"""Camera lens, 6 elements, 29.011 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    5: (0.0, -0.000305557335, -2.89028875e-05, -0.000101206948, 2.19702791e-05, -1.37990575e-05, 6.4452398e-06, -1.39791401e-06, 1.09741262e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.3821, 3.3, 1.882997),  # 1
    (-27.1565, 0.81, 1.755199),
    (25.0807, 2.5, None),
    (INF, 3.08, None),
    (-18.0434, 1.2, 1.519992),  # 5
    (-134.7771, 1.19, None),
    (-36.4424, 3.2, 1.882997),
    (-9.8999, 2.16, None),
    (-10.2506, 0.85, 1.761821),
    (145.041, 2.87, None),  # 10
    (39.7785, 4.86, 1.834807),
    (-51.6599, 2.5, None),
    (INF, 2.8, 1.55),
    (INF, 6.187629, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9465195B2/example-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
