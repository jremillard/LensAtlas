"""Camera lens, 5 elements, 4.4 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.52344, 0.00037933, 0.00019937, -5.8843e-06, -5.2792e-07, 8.1861e-08),
    7: (-2.3438, 0.00065833, 5.7156e-05, -2.2859e-05, 4.651e-06, -2.8499e-07),
    9: (-8.0635, -0.0001944, 0.00010483, -2.1995e-05, 1.8697e-06, -4.2737e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.74, 1.17, 1.492),  # 1
    (3.39, 9.04, None),
    (INF, 1.0, 1.492),
    (INF, 3.6, None),
    (9.468, 1.5, 1.48749),  # 5
    (-8.173, 0.5, None),
    (7.128, 3.2, 1.492),
    (-3.5, 1.2, 1.583),
    (-41.355, 0.5, None),
    (-10.29, 1.2, 1.583),  # 10
    (-74.509, 1.0, None),
    (INF, 2.8, 1.51633),
    (INF, 1.793075, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-5")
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
