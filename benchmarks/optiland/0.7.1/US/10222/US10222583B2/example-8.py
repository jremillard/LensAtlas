"""Wide-angle lens, 3 elements, 0.64 mm, f/2.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.032  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-8.9858, 0.063348, -0.018573, 0.0028706, -0.00022077, 6.9965e-06),
    2: (-23.224, 0.24219, -0.093895, 0.038686, -0.18527, 0.18539),
    4: (-6.0319, -1.7447, 11.304, -233.56, -3917.8, 37261.0),
    5: (-0.74618, 17.655, -192.45, 1262.0, -3912.3, 2627.9),
    6: (-1.4085, 20.282, -328.4, 1899.6, -4684.3, 4900.5),
    7: (7.7767, 5.8881, -60.67, 278.81, -667.9, 726.39),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.26, 1.645, 1.534),  # 1
    (-1.506, 0.686, None),
    (INF, 0.02, None),
    (1.09, 0.511, 1.544),
    (-0.228, 0.071, None),  # 5
    (-0.257, 0.2, 1.639),
    (-1.711, 0.2, None),
    (INF, 0.3, 1.517),
    (INF, 0.117, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10222583B2/example-8")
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
