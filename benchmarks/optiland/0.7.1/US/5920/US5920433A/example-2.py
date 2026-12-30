"""Camera lens, 10 elements, 22.8 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.26228, 2.85154e-06, -8.77607e-10, 4.09913e-13, -7.20761e-17),
    16: (0.164084, -4.66136e-06, 8.37664e-11, -3.683e-12, 2.39132e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (118.829, 3.2, 1.49171),  # 1
    (29.808, 19.26, None),
    (35.284, 2.0, 1.51633),
    (20.805, 13.31, None),
    (-78.541, 2.0, 1.60311),  # 5
    (311.087, 7.1, None),
    (47.391, 5.65, 1.84666),
    (-629.939, 11.95, None),
    (-163.558, 4.52, 1.834),
    (-44.398, 8.55, None),  # 10
    (-26.656, 2.5, 1.84666),
    (41.606, 14.83, 1.6968),
    (-39.384, 10.0, None),
    (51.558, 16.78, 1.60311),
    (-163.385, 15.4, None),  # 15
    (64.745, 11.62, 1.49171),
    (-58.805, 2.85, None),
    (-41.53, 2.5, 1.51633),
    (-101.21, 20.07438, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5920433A/example-2")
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
