"""Camera lens, 6 elements, 17.84 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.89  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000372951, 3.24602e-06, 5.33404e-08, 2.01818e-08, -9.51799e-10, 1.9126e-11),
    10: (0.0, -0.000328215, -1.8324e-05, 0.0, 0.0, 0.0, 0.0),
    11: (19.98002, 9.7327e-05, -3.03423e-06, -1.89893e-07, 1.32511e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.961, 0.8, 1.51633),  # 1
    (13.937, 1.92, None),
    (-25.434, 0.6, 1.64769),
    (7.318, 2.79, 1.883),
    (-27.723, 0.9, None),  # 5
    (INF, 1.1, None),
    (15.266, 2.62, 1.883),
    (-7.705, 0.6, 1.6727),
    (11.738, 1.47, None),
    (-24.824, 1.1, 1.854),  # 10
    (-26.317, 11.597, None),
    (INF, 1.4, 1.51633),
    (INF, 0.699807, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10845572B2/example-3")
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
