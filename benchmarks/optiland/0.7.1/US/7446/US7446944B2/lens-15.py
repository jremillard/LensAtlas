"""Camera lens, 12 elements, 49.99 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -1.132e-06, 4.95e-10, -1.325e-13, 6.213e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (-290.07, 4.0, 1.48751),
    (50.119, 16.2, None),
    (-122.32, 7.5, 1.75528),
    (-70.795, 11.7, None),  # 5
    (-52.708, 4.1, 1.65416),
    (-658.79, 1.3, None),
    (434.01, 18.0, 1.52875),
    (-60.43, 0.3, None),
    (78.863, 15.4, 1.49702),  # 10
    (-196.68, 10.361, None),
    (46.639, 16.7, 1.72005),
    (-143.3, 4.0, 1.65416),
    (103.66, 1.0, None),
    (92.48961, 4.0, 1.71743),  # 15
    (31.623, 9.32, None),
    (INF, 7.0, None),
    (-31.851, 4.0, 1.67276),
    (114.65, 3.56, None),
    (-170.31, 7.3, 1.74104),  # 20
    (-47.315, 0.2, None),
    (202.42, 7.5, 1.52857),
    (-74.452, 0.2, None),
    (69.783, 10.4, 1.49702),
    (-82.937, 36.004, None),  # 25
    (INF, -0.021573, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7446944B2/lens-15")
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
