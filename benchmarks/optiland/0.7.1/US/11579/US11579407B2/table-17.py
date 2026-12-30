"""Telephoto lens, 3 elements, 34.21 mm, f/3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (95.3334, 0.0023192, 0.00051817, -0.00012642, 9.9896e-06, -3.576e-07, 1.8212e-09, 3.5403e-10, -1.3557e-11, 1.7492e-13),
    2: (65.8266, 0.0028955, 0.00055083, -0.00012274, 7.242e-06, 7.211e-08, -3.1409e-08, 1.7738e-09, -4.5708e-11, 4.7701e-13),
    6: (-1.4194, 0.0048022, 0.00032876, -0.00014949, 2.212e-05, -1.899e-06, 1.0311e-07, -3.5144e-09, 6.9404e-11, -6.1258e-13),
    7: (-7.5736, -0.0035681, 0.0011586, -0.00019655, 2.1735e-05, -1.5978e-06, 7.8847e-08, -2.5562e-09, 5.0255e-11, -4.6077e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-46.3508, 0.3214, 1.546),  # 1
    (-38.9853, 0.2639, None),
    (INF, 0.025, None),
    (95.8168, 1.1864, 1.642),
    (-14.3185, 3.2033, None),  # 5
    (-3.7629, 1.1065, 1.666),
    (-4.8527, 7.4775, None),
    (INF, 0.21, 1.517),
    (INF, 22.620663, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11579407B2/table-17")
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
