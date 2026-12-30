"""Camera lens, 7 elements, 26 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.16027, -1.0812e-05, -8.747e-07, 2.319e-08, -2.831e-10, 0.0),
    12: (1.86379, 8.402e-05, -1.3126e-07, 1.0935e-08, -1.2076e-10, 7.082e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-16.362, 1.0, 1.8467),  # 1
    (-67.915, 0.1, None),
    (30.544, 2.5, 1.883),
    (-20.7579, 0.1, None),
    (INF, 4.74, None),  # 5
    (-10.198, 0.8, 1.5955),
    (54.454, 3.11, 1.883),
    (-14.721, 3.62, None),
    (-14.435, 0.8, 1.80809),
    (-25.787, 2.43, None),  # 10
    (128.626, 3.44, 1.85135),
    (-18.8376, 2.78, None),
    (-17.1852, 1.2, 1.72151),
    (-495.639, 10.12, None),
    (INF, 1.3, 1.5168),  # 15
    (INF, 0.544132, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9297983B2/example-9")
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
