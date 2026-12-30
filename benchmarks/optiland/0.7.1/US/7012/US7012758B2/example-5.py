"""Wide-angle projection lens for a mirror chip, 10.44 mm, F/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.24443e-06, -1.1822e-09, -3.67403e-12, 4.80843e-15),
    6: (-0.87734, -5.43743e-06, -8.54385e-09, -1.04337e-11, 8.11728e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (68.8151, 3.2, 1.6031),  # 1
    (35.923, 11.6172, None),
    (62.2452, 2.5, 1.713),
    (28.6619, 7.4286, None),
    (35.7256, 3.0, 1.5305),  # 5
    (16.4987, 20.0, None),
    (INF, 67.0, 1.5168),
    (INF, 5.0, None),
    (152.223, 3.5685, 1.7859),
    (-148.434, 5.0892, None),  # 10
    (43.4957, 2.714, 1.834),
    (87.8835, 24.1614, None),
    (INF, 5.1249, None),
    (-50.7238, 1.0, 1.8061),
    (23.5256, 3.5205, 1.4875),  # 15
    (-34.5179, 14.5594, None),
    (114.84, 1.2, 1.8061),
    (41.7463, 7.3874, 1.4875),
    (-35.8314, 0.2, None),
    (32.1309, 6.7326, 1.497),  # 20
    (-112.874, 4.8359, None),
    (INF, 24.0, 1.5168),
    (INF, 3.5, None),
    (INF, 3.0, 1.5085),
    (INF, 0.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012758B2/example-5")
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
