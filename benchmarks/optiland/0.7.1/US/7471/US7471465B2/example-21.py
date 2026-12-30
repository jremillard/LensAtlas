"""Small fisheye lens, 5 elements, 0.48 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.024  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-8.48, 0.006441, -4.867e-06, -2.993e-06, 1.979e-08),
    4: (-3.3533, 0.00714, 0.004873, 0.0002212, -9.288e-05),
    6: (-0.7037, -0.01643, -0.001625, 0.001488, -0.0001353),
    10: (-2.9115, -0.01167, 0.07251, -0.0324, 0.0),
    11: (-2.6448, -0.01934, 0.002737, 0.02761, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.615, 0.8, 1.5251),  # 1
    (9.062, 2.71, None),
    (54.535, 0.6, 1.5251),
    (1.801, 1.65, None),
    (-13.067, 0.7, 1.5251),  # 5
    (1.636, 0.241, None),
    (2.561, 5.14, 1.9068),
    (21.995, 0.147, None),
    (INF, 0.7, None),
    (1.787, 2.372, 1.5891),  # 10
    (-0.834, 0.5, None),
    (INF, 0.3, 1.5163),
    (INF, 0.275, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-21")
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
