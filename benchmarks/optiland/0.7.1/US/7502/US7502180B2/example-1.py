"""Camera lens, 5 elements, 1.306 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.065  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-2.2388, 0.00424507, 0.00148443, -0.000129917, 1.19586e-05),
    10: (-3.791, 0.00257583, 0.0042815, -0.00108079, 0.000225792),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.56, 1.0, 1.883),  # 1
    (2.2, 2.77, None),
    (-4.464, 4.0, 1.92286),
    (-5.057, 2.74, None),
    (INF, 0.82, None),  # 5
    (7.864, 3.15, 1.58313),
    (-2.86, 1.0, 1.92286),
    (-8.963, 0.2, None),
    (4.239, 2.6, 1.52542),
    (-5.934, 0.2, None),  # 10
    (INF, 2.5, 1.54771),
    (INF, 0.5, None),
    (INF, 0.5, 1.51633),
    (INF, 0.5, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7502180B2/example-1")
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
